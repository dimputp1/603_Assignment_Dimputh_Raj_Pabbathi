
# Name: Dimputh
# Date of Birth: 22/09/2003
# Assignment: Harry Potter Non-English Word Count using mrjob

from mrjob.job import MRJob
import re
from spellchecker import SpellChecker

WORD_RE = re.compile(r"[a-zA-Z]+")

class MRNonEnglish(MRJob):

    def mapper_init(self):
        self.spell = SpellChecker()

    # ---------------- MAP ----------------
    def mapper(self, _, line):
        words = WORD_RE.findall(line)
        for word in words:
            if word.lower() not in self.spell:
                yield word, 1

    # ---------------- REDUCE ----------------
    def reducer(self, word, counts):
        yield word, sum(counts)

if __name__ == "__main__":
    MRNonEnglish.run()
