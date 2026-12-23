"""Модульные тесты запросов РК1."""

import unittest

from main import Computer, ComputerHardDrive, HardDrive, query_g1, query_g2, query_g3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.computers = [Computer(1, "бета"), Computer(2, "альфа"),
                          Computer(3, "А без диска")]
        self.drives = [HardDrive(10, "Disk 1", 100, 1),
                       HardDrive(20, "Disk 2", 200, 2),
                       HardDrive(30, "Disk 3", 500, 2)]

    def test_g1_selects_cyrillic_a_and_excludes_computers_without_drives(self):
        self.assertEqual(query_g1(self.computers, self.drives),
                         [("альфа", [("Disk 2", 200), ("Disk 3", 500)])])
        self.assertEqual(query_g1([], self.drives), [])

    def test_g2_maximum_and_descending_order(self):
        self.assertEqual(query_g2(self.computers, self.drives),
                         [("альфа", 500), ("бета", 100)])
        self.assertEqual(query_g2(self.computers, []), [])

    def test_g3_many_to_many_and_sorting(self):
        links = [ComputerHardDrive(1, 20), ComputerHardDrive(2, 20),
                 ComputerHardDrive(1, 10), ComputerHardDrive(99, 10),
                 ComputerHardDrive(1, 99)]
        self.assertEqual(query_g3(self.computers, self.drives, links),
                         [("альфа", "Disk 2", 200), ("бета", "Disk 2", 200),
                          ("бета", "Disk 1", 100)])
        self.assertEqual(query_g3(self.computers, self.drives, []), [])


if __name__ == "__main__":
    unittest.main()
