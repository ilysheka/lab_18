from lab_18 import curator, exponate, fio_curator
import unittest

class TestMuseumExponateAndCurator(unittest.TestCase):

    def setUp(self):
        self.musExp = exponate('Статуя')
        self.musCur = curator()
    
    def test_exponate_check_wet(self):
        '''Проверка метода check_wet'''
        new_wet = self.musExp.check_wet()
        self.assertEqual(new_wet, self.musExp.wet)
    
    def test_exponate_append_node(self):
        '''Проверка метода append_node'''
        global _last_index_node
        self.musExp.append_node(70)
        self.assertEqual(self.musExp.nodes_climate[self.musExp._number_node], 70)
    
    def test_exponate_question_ab_max(self):
        new = self.musExp.question_about_max_wet()
        self.assertEqual(new, self.musExp.max_wet)

    def test_exponate_warning(self):
        self.musExp.warning()

    def test_exponate_ccw(self):
        self.musExp.control_check_wet()

    def test_exponate_output(self):
        self.musExp.output_information_about_wet()

    def test_exponate_str(self):
        text = 'Экспонат "Статуя" имеет максимальную допустимую влажность {0}%'.format(self.musExp.max_wet)
        self.assertEqual(str(self.musExp), text)

    def test_cur_question_fio(self):
        fio = self.musCur.question_about_fio_cur()
        self.assertEqual(self.musCur.fname_cur + ' ' + self.musCur.sname_cur + ' ' + self.musCur.ot_cur, fio)

    def test_cur_str(self):
        global fio_curator
        text = 'Вашего куратора зовут ' + ' '.join(fio_curator)
        self.musCur.fname_cur = fio_curator[0]
        self.musCur.sname_cur = fio_curator[1]
        self.musCur.ot_cur = fio_curator[2]
        self.assertEqual(text, str(self.musCur))

if __name__ == '__main__':
    unittest.main()