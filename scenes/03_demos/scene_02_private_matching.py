from manim import *
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from library.ehe_primitives import PlaintextBlock

class PrivateMatching(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene02.mp3")
        
        # 1. Trích xuất đặc trưng truyền thống
        user_image = PlaintextBlock(label_text="User Face").shift(LEFT * 4)
        cnn_box = Rectangle(width=2, height=1.5, color=BLUE).move_to(ORIGIN)
        cnn_text = Text("CNN", font_size=24).move_to(cnn_box)
        feature_vector = Text("[0.1, 0.3, -0.5, ...]", font_size=24).shift(RIGHT * 4)
        
        arrow_in = Arrow(user_image.get_right(), cnn_box.get_left())
        arrow_out = Arrow(cnn_box.get_right(), feature_vector.get_left())
        
        self.play(FadeIn(user_image))
        self.play(GrowArrow(arrow_in), FadeIn(VGroup(cnn_box, cnn_text)))
        self.play(GrowArrow(arrow_out), Write(feature_vector))
        self.wait(1)
        
        # 2. Cảnh báo rủi ro bảo mật
        risk_box = SurroundingRectangle(feature_vector, color=RED, buff=0.2)
        risk_text = Text("Privacy Risk!", color=RED, font_size=28).next_to(risk_box, UP)
        
        self.play(Create(risk_box), Write(risk_text))
        self.play(Indicate(risk_text, color=RED, scale_factor=1.2))
        
        explanation = Text("Biometric features are exposed", font_size=20).next_to(risk_box, DOWN)
        self.play(Write(explanation))
        self.wait(2)