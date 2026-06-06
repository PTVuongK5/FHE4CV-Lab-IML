from manim import *
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from library.ehe_primitives import CiphertextBlock

class EndToEnd(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene06.mp3")
        col_left = Text("Traditional", color=BLUE).shift(LEFT * 3 + UP * 3)
        col_right = Text("CryptoFace", color=RED).shift(RIGHT * 3 + UP * 3)
        self.play(Write(col_left), Write(col_right))
        
        line = Line(UP * 4, DOWN * 4)
        self.play(Create(line))
        
        trad_flow = VGroup(Text("Raw Image", font_size=24), Text("Raw Features", font_size=24)).arrange(DOWN, buff=1.5).next_to(col_left, DOWN, buff=1)
        crypto_flow = VGroup(CiphertextBlock(label_text="E(Image)"), CiphertextBlock(label_text="E(Features)")).arrange(DOWN, buff=1).next_to(col_right, DOWN, buff=1)
        
        self.play(FadeIn(trad_flow))
        self.play(FadeIn(crypto_flow))
        
        conclusion = Text("Privacy Preserved at All Stages!", color=GREEN).shift(DOWN * 3)
        self.play(Write(conclusion), Indicate(crypto_flow))
        self.wait(2)