import pytest
from television import *

class Test:
    def setup_method(self):
        self.tv_1 = Television()

    def teardown_method(self):
        del self.tv_1

    def test_init(self):
        assert self.tv_1.__str__() == 'Power = False, Channel = 0, Volume = 0'

    def test_power(self):
        self.tv_1.power()
        assert self.tv_1.__str__() == 'Power = True, Channel = 0, Volume = 0'

        self.tv_1.power()
        assert self.tv_1.__str__() == 'Power = False, Channel = 0, Volume = 0'

    def test_mute(self):
        self.tv_1.power()
        self.tv_1.mute()