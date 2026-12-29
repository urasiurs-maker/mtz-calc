from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner


class MTZApp(App):
    def build(self):
        self.title = 'Расчёт ТО и МТЗ Двигателя'
        layout = BoxLayout(orientation='vertical', padding=10, spacing=8)

        layout.add_widget(Label(text='[b]Расчёт ТО и МТЗ Двигателя[/b]',
                                markup=True, size_hint_y=0.7))

        # Выбор: известен ли ток статора
        self.choice_stator = Spinner(
            text='Ток статора известен?',
            values=('Да', 'Нет'),
            size_hint_y=0.6
        )
        layout.add_widget(self.choice_stator)

        # Поля ввода (показываем/скрываем по выбору)
        self.lbl_stator = Label(text='Номинальный ток статора, А')
        self.in_stator = TextInput(hint_text='например 139')
        layout.add_widget(self.lbl_stator)
        layout.add_widget(self.in_stator)

        self.lbl_power = Label(text='Мощность, кВт')
        self.in_power = TextInput(hint_text='например 1250')
        layout.add_widget(self.lbl_power)
        layout.add_widget(self.in_power)

        self.lbl_voltage = Label(text='Напряжение, кВ')
        self.in_voltage = TextInput(hint_text='например 6.3')
        layout.add_widget(self.lbl_voltage)
        layout.add_widget(self.in_voltage)

        self.lbl_cos = Label(text='cos φ')
        self.in_cos = TextInput(hint_text='например 0.9')
        layout.add_widget(self.lbl_cos)
        layout.add_widget(self.in_cos)

        self.lbl_eff = Label(text='КПД (например 0.91)')
        self.in_eff = TextInput(hint_text='например 0.91')
        layout.add_widget(self.lbl_eff)
        layout.add_widget(self.in_eff)

        # Кратность пускового тока
        layout.add_widget(Label(text='Кратность пускового тока'))
        self.in_inrush = TextInput(hint_text='например 6.48')
        layout.add_widget(self.in_inrush)

        # Выбор реле
        self.choice_relay = Spinner(
            text='Выберите реле',
            values=('РТ-80 (1.8)', 'РТ-40 (1.5)', 'Цифровое (1.3)'),
            size_hint_y=0.6
        )
        layout.add_widget(self.choice_relay)

        btn = Button(text='Рассчитать', size_hint_y=0.8)
        btn.bind(on_press=self.calculate)
        layout.add_widget(btn)

        self.result = Label(text='Результат появится здесь', size_hint_y=1.2)
        layout.add_widget(self.result)

        return layout

    def calculate(self, instance):
        try:
            inrush = float(self.in_inrush.text.replace(',', '.'))

            if self.choice_stator.text == 'Да':
                stator = float(self.in_stator.text.replace(',', '.'))
            else:
                power = float(self.in_power.text.replace(',', '.'))
                voltage = float(self.in_voltage.text.replace(',', '.'))
                cos = float(self.in_cos.text.replace(',', '.'))
                eff = float(self.in_eff.text.replace(',', '.'))
                stator = power / (1.73 * voltage * cos * eff)

            if '1.8' in self.choice_relay.text:
                offset = 1.8
            elif '1.5' in self.choice_relay.text:
                offset = 1.5
            else:
                offset = 1.3

            ust = inrush * stator * offset
            self.result.text = (f'Ток статора: {round(stator, 2)} А\n'
                                f'Ток уставки: {round(ust, 2)} А')
        except Exception as e:
            self.result.text = f'Ошибка: проверьте ввод ({e})'


if __name__ == '__main__':
    MTZApp().run()