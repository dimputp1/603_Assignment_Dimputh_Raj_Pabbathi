# Name: Dimputh
# Date of Birth: 22/09/2003
# Assignment: Harry Potter MapReduce using mrjob

from mrjob.job import MRJob
import re

WORD_RE = re.compile(r"[a-zA-Z]+")

class MRWordCount(MRJob):

    # ---------------- MAP ----------------
    def mapper(self, _, line):
        words = WORD_RE.findall(line.lower())
        for word in words:
            yield word, 1

    # ---------------- REDUCE ----------------
    def reducer(self, word, counts):
        yield word, sum(counts)

if __name__ == "__main__":
    MRWordCount.run()
