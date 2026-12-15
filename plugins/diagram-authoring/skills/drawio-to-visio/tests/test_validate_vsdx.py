from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = REPO_ROOT / "scripts" / "validate_vsdx.py"

CONTENT_TYPES_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
PACKAGE_RELS_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
DOCUMENT_RELS_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
VISIO_NS = "http://schemas.microsoft.com/office/visio/2012/main"


def minimal_vsdx_parts() -> dict[str, str]:
    return {
        "[Content_Types].xml": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="{CONTENT_TYPES_NS}">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/visio/document.xml" ContentType="application/vnd.ms-visio.drawing.main+xml"/>
  <Override PartName="/visio/pages/pages.xml" ContentType="application/vnd.ms-visio.pages+xml"/>
  <Override PartName="/visio/pages/page1.xml" ContentType="application/vnd.ms-visio.page+xml"/>
</Types>
""",
        "_rels/.rels": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="{PACKAGE_RELS_NS}">
  <Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/document" Target="visio/document.xml"/>
</Relationships>
""",
        "visio/document.xml": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<VisioDocument xmlns="{VISIO_NS}" xmlns:r="{DOCUMENT_RELS_NS}"/>
""",
        "visio/_rels/document.xml.rels": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="{PACKAGE_RELS_NS}">
  <Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/pages" Target="pages/pages.xml"/>
</Relationships>
""",
        "visio/pages/pages.xml": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<Pages xmlns="{VISIO_NS}" xmlns:r="{DOCUMENT_RELS_NS}">
  <Page ID="0" Name="Page-1" NameU="Page-1"><Rel r:id="rId1"/></Page>
</Pages>
""",
        "visio/pages/_rels/pages.xml.rels": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="{PACKAGE_RELS_NS}">
  <Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/page" Target="page1.xml"/>
</Relationships>
""",
        "visio/pages/page1.xml": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<PageContents xmlns="{VISIO_NS}">
  <Shapes><Shape ID="1" NameU="Rectangle"><Text>Visible page text</Text></Shape></Shapes>
</PageContents>
""",
        "docProps/padding.xml": "<padding>" + ("x" * 2048) + "</padding>",
    }


class ValidateVsdxTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.output = Path(self.temp_dir.name) / "fixture.vsdx"

    def write_package(self, parts: dict[str, str]) -> Path:
        with zipfile.ZipFile(self.output, "w", compression=zipfile.ZIP_STORED) as archive:
            for name, content in parts.items():
                archive.writestr(name, content)
        return self.output

    def validate(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(self.output), *args],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def assert_rejected(self, result: subprocess.CompletedProcess[str]) -> None:
        self.assertNotEqual(
            result.returncode,
            0,
            msg=f"validator unexpectedly accepted package:\n{result.stdout}",
        )

    def test_accepts_minimal_valid_visio_opc_package(self) -> None:
        self.write_package(minimal_vsdx_parts())

        result = self.validate("--expect", "Visible page text")

        self.assertEqual(result.returncode, 0, msg=result.stderr)

    def test_rejects_non_xml_root_relationships_part(self) -> None:
        parts = minimal_vsdx_parts()
        parts["_rels/.rels"] = "this is not XML"
        self.write_package(parts)

        self.assert_rejected(self.validate())

    def test_rejects_page_with_wrong_visio_namespace_and_root(self) -> None:
        parts = minimal_vsdx_parts()
        parts["visio/pages/page1.xml"] = (
            '<NotPageContents xmlns="https://example.invalid/not-visio">'
            '<Shape ID="1"><Text>Visible page text</Text></Shape>'
            "</NotPageContents>"
        )
        self.write_package(parts)

        self.assert_rejected(self.validate())

    def test_rejects_unreferenced_page_xml(self) -> None:
        parts = minimal_vsdx_parts()
        parts["visio/pages/_rels/pages.xml.rels"] = f"""\
<Relationships xmlns="{PACKAGE_RELS_NS}">
  <Relationship Id="rId1" Type="http://schemas.microsoft.com/visio/2010/relationships/page" Target="missing-page.xml"/>
</Relationships>
"""
        self.write_package(parts)

        self.assert_rejected(self.validate())

    def test_expect_text_must_be_visible_in_a_referenced_page(self) -> None:
        parts = minimal_vsdx_parts()
        parts["visio/pages/page1.xml"] = parts["visio/pages/page1.xml"].replace(
            "Visible page text", "Different visible text"
        )
        parts["docProps/hidden.xml"] = "<metadata>Secret marker</metadata>"
        self.write_package(parts)

        self.assert_rejected(self.validate("--expect", "Secret marker"))

    def test_expect_text_must_belong_to_a_shape(self) -> None:
        parts = minimal_vsdx_parts()
        parts["visio/pages/page1.xml"] = f"""\
<PageContents xmlns="{VISIO_NS}">
  <Text>Detached page annotation</Text>
  <Shapes><Shape ID="1" NameU="Rectangle"/></Shapes>
</PageContents>
"""
        self.write_package(parts)

        self.assert_rejected(self.validate("--expect", "Detached page annotation"))

    def test_rejects_package_member_that_escapes_the_package_root(self) -> None:
        parts = minimal_vsdx_parts()
        parts["../../payload.txt"] = "not a valid OPC member"
        self.write_package(parts)

        self.assert_rejected(self.validate())

    def test_rejects_invalid_relationship_target_mode(self) -> None:
        parts = minimal_vsdx_parts()
        parts["_rels/.rels"] = parts["_rels/.rels"].replace(
            'Target="visio/document.xml"',
            'Target="visio/document.xml" TargetMode="Unknown"',
        )
        self.write_package(parts)

        self.assert_rejected(self.validate())

    def test_content_type_override_requires_absolute_part_name(self) -> None:
        parts = minimal_vsdx_parts()
        parts["[Content_Types].xml"] = parts["[Content_Types].xml"].replace(
            'PartName="/visio/document.xml"',
            'PartName="visio/document.xml"',
        )
        self.write_package(parts)

        self.assert_rejected(self.validate())


if __name__ == "__main__":
    unittest.main()
