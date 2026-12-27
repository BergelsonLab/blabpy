from io import StringIO
from unittest import TestCase

from blabpy.seedlings.merge import FIXME, create_merged, read_annotations_csv


class TestAnnotationMerge(TestCase):
    def merge(self, old, new, mode='audio'):
        header = 'annotid,word' if mode == 'audio' else 'labeled_object.id,labeled_object.object'
        output = StringIO()
        flags = create_merged(StringIO(f'{header}\n{new}'),
                              StringIO(f'{header},basic_level\n{old}'), output, mode)
        output.seek(0)
        return flags, read_annotations_csv(output)['basic_level'].tolist()

    def test_blank_id_does_not_transfer_a_label(self):
        for mode in ('audio', 'video'):
            with self.subTest(mode=mode):
                result = self.merge(',pup,dog\n0x123456,kitten,cat', ',pup\n0x123456,kitten', mode)
                self.assertEqual(result, ((False, False, True), [FIXME, 'cat']))

    def test_repeated_na_is_not_a_duplicate_id(self):
        result = self.merge('NA,pup,dog\nNA,kitten,cat', 'NA,pup\nNA,kitten')
        self.assertEqual(result, ((False, False, True), [FIXME, FIXME]))

    def test_real_duplicate_still_reports_an_error(self):
        result = self.merge('0x123456,pup,dog\n0x123456,kitten,cat', '0x123456,pup')
        self.assertEqual(result, ((True, False, False), [FIXME]))

    def test_changed_word_still_requires_review(self):
        result = self.merge('0x123456,pup,dog', '0x123456,kitten')
        self.assertEqual(result, ((False, True, False), [FIXME]))
