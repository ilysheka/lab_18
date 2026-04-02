# Контроль влажности в музеях. 
# Предметная область: Сохранение культурного наследия.
# Функционал: Мониторинг влажности для каждого экспоната (у каждого свои требования), 
# запись истории климата в журнал, оповещение куратора о критических рисках. 
# Возможные сущности: Гигрометр, Экспонат, Климатический сценарий, Куратор

# Задания:
# - используйте при описании конструкторов значения по умолчанию;
# - добавьте в описание класса метод __str__() для строкового представления значений
# атрибутов экземпляра класса;
# - используйте генерацию идентификаторов для классов, согласно индивидуального
# задания;
# - разработайте тесты для проведения модульного тестирования созданных методов в
# этой работе: конструкторов по умолчанию, строкового представления значений и
# генерации идентификаторов.
import time
import unittest

fio_curator = []
_last_index_node = 0
def _next_node():
    global _last_index_node
    _last_index_node += 1
    return _last_index_node

class gigrometr:
    def __init__(self, wet = 0):
        self.wet = wet
    
    def check_wet(self):
        '''
        Ввод влажности в атрибут wet
        '''
        try:
            self.wet = int(input('Проверьте влажность экспоната на гигрометре и введите текущую влажность: '))
            return self.wet
        except:
            print('Введены некорректные данные. Попробуем снова!')
            return self.check_wet()
    

class Climate_scenary:
    def __init__(self):
        global _last_index_node
        self.nodes_climate = {}
        self._number_node = _last_index_node
    
    def append_node(self, climate):
        '''
        Сохраняет измерения влажности в атрибут nodes_climate
        '''
        self._number_node = _next_node()
        self.nodes_climate[self._number_node] = climate
        return climate


class curator:
    def __init__(self, f_cur = None, s_cur = None, o_cur = None):
        self.fname_cur = f_cur
        self.sname_cur = s_cur
        self.ot_cur = o_cur

    def __str__(self):
        return 'Вашего куратора зовут {0} {1} {2}'.format(self.fname_cur, self.sname_cur, self.ot_cur)

    def question_about_fio_cur(self):
        '''
        Вводим ФИО куратора
        '''
        try:
            self.fname_cur, self.sname_cur, self.ot_cur = input('Введите ФИО куратора: ').split()
        except:
            print('Неверный ввод данных. Повторим!')
            return self.question_about_fio_cur()
        
        global fio_curator
        fio_curator.append(self.fname_cur)
        fio_curator.append(self.sname_cur)
        fio_curator.append(self.ot_cur)
        return ' '.join(fio_curator)


class exponate(gigrometr, Climate_scenary):
    def __init__(self, name_exp):
        '''
        Дочерний класс, объединяющий 2 прошлых. Класс(объект) куратор - обособлен.
        '''
        gigrometr.__init__(self)
        Climate_scenary.__init__(self)
        self.name_exp = name_exp
        self.max_wet = 0

    def __str__(self):
        return 'Экспонат "{0}" имеет максимальную допустимую влажность {1}%'.format(self.name_exp, self.max_wet)
    
    def question_about_max_wet(self):
        '''
        Ввод максимальной допустимой влажности в атрибут max_wet
        '''
        try:
            self.max_wet = int(input(f'Спросите у куратора, какова наибольшая влажность у экспоната "{self.name_exp}", и напишите: '))
        except:
            print('Данные введены некорректно. Повторим')
            self.question_about_max_wet()
        return self.max_wet
    
    def warning(self):
        '''
        При вызове выводит критическое сообщение
        '''
        return 'Влажность экспоната "{0}" превысила норму! Нужно уведомить куратора'.format(self.name_exp)

    def control_check_wet(self):
        print(f'Проверим влажность экспоната "{self.name_exp}" в течение минуты. Вносите данные каждые 10 секунд.')
        counter = 0
        while counter != 6:
            '''
            После ввода информации застывает на 9 секунд, и на 10 секунде записать информацию можно снова
            '''
            self.check_wet()
            self.append_node(self.wet)
            counter += 1
            # time.sleep(9) # Комментировать, если нужно ускорить программу
        for n in self.nodes_climate:
            '''
            Вывод список измерений, также проверяя на критическую
            '''
            if self.nodes_climate[n] > self.max_wet:
                print(f'{n}: {self.nodes_climate[n]}% - критическая влажность!')
            else:
                print(f'{n}: {self.nodes_climate[n]}%')

    def output_information_about_wet(self):
        message = 'Влажность экспоната "{0}" в пределах нормы.'.format(self.name_exp)

        for m in self.nodes_climate:
            '''
            Выводим сообщение, если есть критическая влажность
            '''
            if self.nodes_climate[m] > self.max_wet:
                message = self.warning()
                break
        print(message)
    
if __name__ == '__main__':
    cur = curator()
    cur.question_about_fio_cur()
    statue = exponate('статуя')
    statue.question_about_max_wet()
    statue.control_check_wet()
    print(statue)
    print(cur)
    statue.output_information_about_wet()

        
    
    # print(control_wet.__mro__)
# При множественном наследовании Python использует порядок разрешения методов 
# (Method Resolution Order, MRO) для определения, какой метод из родительских 
# классов вызывать. Порядок поиска методов можно проверить через атрибут __mro__