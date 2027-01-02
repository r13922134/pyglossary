import unittest

from glossary_v2_test import TestGlossaryBase


class TestGlossaryJMnedict(TestGlossaryBase):
	def __init__(self, *args, **kwargs):
		TestGlossaryBase.__init__(self, *args, **kwargs)

		self.dataFile |= {
			"2-ja-en-jmnedict.xml",
			"2-ja-en-jmnedict.txt",
		}

	def test_convert_jmnedict_txt(self):
		self.convert(
			"2-ja-en-jmnedict.xml",
			"2-ja-en-jmnedict-2.txt",
			compareText="2-ja-en-jmnedict.txt",
			inputFormat="JMnedict",
			outputFormat="Tabfile",
		)


if __name__ == "__main__":
	unittest.main()
