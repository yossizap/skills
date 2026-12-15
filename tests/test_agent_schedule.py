import importlib.util
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / 'skills' / 'run-reproducible-benchmark' / 'scripts' / 'agent_schedule.py'
spec = importlib.util.spec_from_file_location('agent_schedule', PATH)
schedule_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(schedule_module)


class ScheduleTests(unittest.TestCase):
    def test_pair_matches_each_task_and_reverses_order(self):
        rows = list(schedule_module.schedule(['task-1', 'task-2'], 2, 'pair'))
        for task in ('task-1', 'task-2'):
            orders = [''.join(r['condition'] for r in rows if r['task'] == task and r['block'] == block)
                      for block in (1, 2)]
            self.assertEqual(set(orders), {'ABBA', 'BAAB'})
            self.assertEqual([order.count('A') for order in orders], [2, 2])

    def test_williams_balances_first_position_and_ordered_neighbors(self):
        rows = list(schedule_module.schedule(['task'], 4, 'williams'))
        orders = [''.join(r['condition'] for r in rows if r['block'] == block)
                  for block in (1, 2, 3, 4)]
        self.assertEqual(set(order[0] for order in orders), set('ABCD'))
        neighbors = [a + b for order in orders for a, b in zip(order, order[1:])]
        self.assertEqual(len(neighbors), 12)
        self.assertEqual(len(set(neighbors)), 12)

    def test_randomized_complete_blocks_are_seeded_and_complete(self):
        tasks = ['task-1', 'task-2']
        rows = list(schedule_module.schedule(tasks, 5, 'randomized-block', seed=42))
        self.assertEqual(rows, list(schedule_module.schedule(tasks, 5, 'randomized-block', seed=42)))
        self.assertNotEqual(rows, list(schedule_module.schedule(tasks, 5, 'randomized-block', seed=43)))
        for task in tasks:
            for block in range(1, 6):
                conditions = [r['condition'] for r in rows if r['task'] == task and r['block'] == block]
                self.assertEqual(set(conditions), set('ABCD'))
                self.assertEqual(len(conditions), 4)
        with self.assertRaises(ValueError):
            list(schedule_module.schedule(tasks, 5, 'randomized-block'))

    def test_three_condition_balances_positions_and_ordered_neighbors(self):
        rows = list(schedule_module.schedule(['task'], 6, 'three-condition'))
        orders = [''.join(r['condition'] for r in rows if r['block'] == block)
                  for block in range(1, 7)]
        self.assertEqual(set(orders), {'ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA'})
        for position in range(3):
            self.assertEqual([sum(order[position] == condition for order in orders)
                              for condition in 'ABC'], [2, 2, 2])
        neighbors = [a + b for order in orders for a, b in zip(order, order[1:])]
        self.assertEqual([neighbors.count(a + b) for a in 'ABC' for b in 'ABC' if a != b],
                         [2] * 6)

    def test_invalid_schedule_rejected(self):
        with self.assertRaises(ValueError):
            list(schedule_module.schedule(['x', 'x'], 2, 'pair'))
        with self.assertRaises(ValueError):
            list(schedule_module.schedule(['x'], 0, 'williams'))


if __name__ == '__main__':
    unittest.main()
