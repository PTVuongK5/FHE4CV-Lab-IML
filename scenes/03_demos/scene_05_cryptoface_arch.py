from manim import *
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from library.ehe_primitives import PlaintextBlock, CiphertextBlock

class CryptoFaceArchitecture(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene05.mp3")
        title = Text("CryptoFace Architecture", font_size=40).to_edge(UP)
        self.play(Write(title))
        
        raw_face = PlaintextBlock(label_text="Raw Face").shift(LEFT * 4)
        encrypted_face = CiphertextBlock(label_text="Encrypted Face").shift(LEFT * 1)
        cnn = Rectangle(width=2, height=1.5, color=YELLOW).shift(RIGHT * 2.5)
        cnn_text = Text("CNN", font_size=24).move_to(cnn)
        features = CiphertextBlock(label_text="Features").next_to(cnn, DOWN, buff=1)
        
        self.play(FadeIn(raw_face))
        self.play(GrowArrow(Arrow(raw_face.get_right(), encrypted_face.get_left())), TransformFromCopy(raw_face, encrypted_face))
        self.play(GrowArrow(Arrow(encrypted_face.get_right(), cnn.get_left())), FadeIn(VGroup(cnn, cnn_text)))
        self.play(GrowArrow(Arrow(cnn.get_bottom(), features.get_top())), TransformFromCopy(encrypted_face, features))
        self.wait(2)