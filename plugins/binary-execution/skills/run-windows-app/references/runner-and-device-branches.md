# Conditional Wine diagnosis

## Runner and bottle identity

For a wrapper such as CrossOver, Bottles, Lutris, Proton, Whisky or Kegworks, start from the runner and bottle that the application actually uses. Record its launch command and settings before invoking bare wine. A separate system Wine installation can create a different prefix and make a successful dependency installation irrelevant to the application.

On macOS distinguish host CPU architecture, executable architecture, Wine's Windows API implementation and any CPU translation layer. Use the wrapper's own launch and logging interface. Record which graphics backend the bottle uses before comparing D3DMetal, WineD3D or a supported DXVK path. Test one backend change with the same input and window mode. Use the installed runner's supported options rather than assuming settings from a different wrapper.

For launchers on either OS, preserve the executable's working directory and arguments. A missing relative resource can resemble a missing runtime. Verify the same bottle is selected from the shell, GUI and generated shortcut.

## Runtime and graphics branch

Use imports, application configuration and the first failure to identify the runtime. Distinguish .NET Framework from modern .NET and inspect the application's target version. Match the redistributable and process architecture. Prefer a supplied, versioned installer when available.

If a display is created but rendering fails, retain a focused graphics log and identify the requested API and actual backend. Check the installed host driver's capabilities and wrapper support before enabling another translation layer. Compare a single change against the same workflow. Routine fixme output alone does not establish a failed graphics implementation.

## USB, HID and instrument utilities

When an application launches but cannot see a device, establish the host's device identity and interface before changing Wine. On Linux inspect VID/PID, the relevant hidraw or USB node and whether the current user can open that interface. Preserve the distinction between enumeration, opening a handle and completing the vendor command.

Check the selected runner's device backend and existing winebus settings for that device. Apply a scoped setting or permission change only when the observed failure calls for it, record its previous value and recheck the actual control operation. A driver-dependent application may require Windows behavior that the available runner does not implement. Device-specific register keys and vendor command sequences belong in that application's procedure.

## Contributions and selection

- The Linux wine-exe-fix candidate contributes prefix identity, import/runtime triage and explicit launcher environment. Its universal win32-prefix rule and incremental runtime-install sequence were excluded.
- The macOS runner candidate contributes bottle/runner identity, CPU-translation awareness and graphics-backend selection.
- The Wine HID candidate contributes host-interface visibility, device-node access and the distinction between detection and control. Its keyboard-specific registry recipe is applied only when the actual runner/device supports it.

Sources reviewed
- https://github.com/bigdata2211it-web/ai-wine-skills/blob/main/SKILL.md
- https://github.com/artificialguybr/wine-macos-ai-runner/blob/main/SKILL.md
- https://github.com/howdeploy/kisa-stack/blob/main/skills/wine-hid-device-tools/SKILL.md
- The installed runner's wine, wineboot, wineserver and winedbg manuals
