import unittest
from aero.swap_tuning import format_sysctl_conf, recommend_swappiness


class TestSwapTuning(unittest.TestCase):
    def test_recommend_swappiness_zram_profiles(self):
        self.assertEqual(recommend_swappiness(4.0, zram_enabled=True), 150)
        self.assertEqual(recommend_swappiness(16.0, zram_enabled=True), 100)
        self.assertEqual(recommend_swappiness(32.0, zram_enabled=True), 60)

    def test_recommend_swappiness_without_zram(self):
        self.assertEqual(recommend_swappiness(8.0, zram_enabled=False), 30)
        self.assertEqual(recommend_swappiness(32.0, zram_enabled=False), 10)

    def test_invalid_ram_raises(self):
        with self.assertRaises(ValueError):
            recommend_swappiness(0)

    def test_format_sysctl_conf(self):
        conf = format_sysctl_conf(100, 50)
        self.assertEqual(conf, "vm.swappiness = 100\nvm.vfs_cache_pressure = 50\n")

    def test_format_sysctl_conf_bounds(self):
        with self.assertRaises(ValueError):
            format_sysctl_conf(250, 50)
