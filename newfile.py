from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.animation import Animation
from kivy.clock import Clock


class MeuApp(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)

        self.entrada = TextInput(
            hint_text="Digite números: 12,45,7",
            size_hint=(1, 0.15),
            multiline=False
        )
        self.add_widget(self.entrada)

        self.btn_calcular = Button(text="CALCULAR", size_hint=(1, 0.12))
        self.btn_calcular.bind(on_press=self.calcular)
        self.add_widget(self.btn_calcular)

        btn_limpar = Button(text="LIMPAR", size_hint=(1, 0.12))
        btn_limpar.bind(on_press=self.limpar)
        self.add_widget(btn_limpar)

        scroll = ScrollView()

        self.resultado = Label(
            text="",
            size_hint_y=None,
            halign="left",
            valign="top",
            color=(0, 1, 0, 1),
            font_size="30sp"  # 🔥 TAMANHO AUMENTADO AQUI
        )

        self.resultado.bind(texture_size=self.resultado.setter('size'))

        scroll.add_widget(self.resultado)
        self.add_widget(scroll)

        self.texto_animacao = ""
        self.indice_animacao = 0

    def calcular(self, instance):

        anim_btn = Animation(size_hint=(1, 0.10), duration=0.08) + Animation(size_hint=(1, 0.12), duration=0.08)
        anim_btn.start(self.btn_calcular)

        entrada = self.entrada.text
        brutos = [n.strip() for n in entrada.split(",")]
        numeros = []

        for n in brutos:
            if n.isdigit():
                if len(n) == 1:
                    numeros.append(f"0{n}")
                else:
                    numeros.append(n)

        linhas = []
        resultados_direita = []
        resultados_soma = []

        for numero in numeros:

            a = int(numero[0])
            b = int(numero[1])

            soma = a + b
            sub = abs(a - b)

            digitos = [d for d in str(soma) + str(sub)]
            soma_digitos = sum(int(d) for d in digitos)

            resultados_direita.append(soma_digitos)
            resultados_soma.append(soma)

            linha = f"{a}+{b}={soma:<3} {a}-{b}={sub:<3}        {'+'.join(digitos)} = {soma_digitos}"
            linhas.append(linha)

        if len(resultados_direita) >= 4:

            valores = resultados_direita[:4]

            resultado1 = valores[0] - valores[1] - valores[2] - valores[3]
            resultado2 = -valores[0] - valores[1] - valores[2] - valores[3]

            linhas.append("")
            linhas.append(f"{resultado1}    {resultado2}")

            ultimo = resultados_direita[-1]
            anteriores = resultados_direita[-4:-1]

            resultado3 = ultimo - anteriores[0] - anteriores[1] - anteriores[2]
            resultado4 = -ultimo - anteriores[0] - anteriores[1] - anteriores[2]

            linhas.append(f"{resultado3}    {resultado4}")

            primeiro_valor = valores[0]

            resultado5 = ultimo - anteriores[0] - anteriores[1] - anteriores[2] - primeiro_valor
            resultado6 = -ultimo - anteriores[0] - anteriores[1] - anteriores[2] - primeiro_valor

            linhas.append(f"{resultado5}    {resultado6}")

            soma_valores = resultados_soma[:4]

            soma_r1 = soma_valores[0] - soma_valores[1] - soma_valores[2] - soma_valores[3]
            soma_r2 = -soma_valores[0] - soma_valores[1] - soma_valores[2] - soma_valores[3]

            soma_ultimo = resultados_soma[-1]
            soma_anteriores = resultados_soma[-4:-1]

            soma_r3 = soma_ultimo - soma_anteriores[0] - soma_anteriores[1] - soma_anteriores[2]
            soma_r4 = -soma_ultimo - soma_anteriores[0] - soma_anteriores[1] - soma_anteriores[2]

            soma_r5 = soma_ultimo - soma_anteriores[0] - soma_anteriores[1] - soma_anteriores[2] - soma_valores[0]
            soma_r6 = -soma_ultimo - soma_anteriores[0] - soma_anteriores[1] - soma_anteriores[2] - soma_valores[0]

            linhas[-3] += f"     {soma_r1}    {soma_r2}"
            linhas[-2] += f"     {soma_r3}    {soma_r4}"
            linhas[-1] += f"     {soma_r5}    {soma_r6}"

            bloco_vermelho = [
                (abs(resultado1), abs(resultado2)),
                (abs(resultado3), abs(resultado4)),
                (abs(resultado5), abs(resultado6)),
            ]

            bloco_azul = [
                (abs(soma_r1), abs(soma_r2)),
                (abs(soma_r3), abs(soma_r4)),
                (abs(soma_r5), abs(soma_r6)),
            ]

            linhas.append("")

            for i in range(3):

                esq_v, dir_v = bloco_vermelho[i]
                soma_esq_v = sum(int(d) for d in str(esq_v))
                soma_dir_v = sum(int(d) for d in str(dir_v))

                esq_a, dir_a = bloco_azul[i]
                soma_esq_a = sum(int(d) for d in str(esq_a))
                soma_dir_a = sum(int(d) for d in str(dir_a))

                linhas.append(
                    f"{soma_esq_v:<5}{soma_dir_v:<5}     {soma_esq_a:<5}{soma_dir_a:<5}"
                )

        self.texto_animacao = "\n".join(linhas)

        self.resultado.text = ""
        self.indice_animacao = 0

        Clock.unschedule(self.efeito_hacker)
        Clock.schedule_interval(self.efeito_hacker, 0.02)

    def efeito_hacker(self, dt):

        if self.indice_animacao < len(self.texto_animacao):
            self.resultado.text += self.texto_animacao[self.indice_animacao]
            self.indice_animacao += 1
        else:
            return False

    def limpar(self, instance):
        self.entrada.text = ""
        self.resultado.text = ""


class AppPrincipal(App):
    def build(self):
        return MeuApp()


AppPrincipal().run()