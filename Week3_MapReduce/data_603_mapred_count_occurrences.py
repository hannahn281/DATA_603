"""Script runs Mapreduce Job to count occurences of all words in text."""

from mrjob.job import MRJob
import re
import sys


class CountWordOccurrences(MRJob):
    """MRJob counts occurrences of words in a text file."""
    # \u2019 is unicode for the curly apostrope which is used throughout the text
    word_regex = re.compile((r"[A-Za-z0-9']+")) 

    def mapper(self, _, line):
        for word in self.word_regex.findall(line):
            yield word.lower(), 1

    def reducer(self, word, counts):
        yield word, sum(counts)


if __name__ == "__main__":

    input_file = "file1.txt"
    mr_job = CountWordOccurrences(args=[input_file])
    sys.argv = ["data_603_mapred_count_occurrences.py", input_file]

    word_counts = {}
    with mr_job.make_runner() as runner:
        runner.run()
        for key, value in mr_job.parse_output(runner.cat_output()):
            word_counts[key] = value

    print(word_counts)
