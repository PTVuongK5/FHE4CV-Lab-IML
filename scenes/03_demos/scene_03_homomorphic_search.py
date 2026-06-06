from manim import *
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from library.ehe_primitives import PlaintextBlock, CiphertextBlock

class HomomorphicSearch(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene03.mp3")
        feature_vector = PlaintextBlock(label_text="Feature Vector").shift(LEFT * 4 + UP * 2)
        encrypted_vector = CiphertextBlock(label_text="Encrypted Vector").shift(RIGHT * 3 + UP * 2)
        
        arrow1 = Arrow(feature_vector.get_right(), encrypted_vector.get_left())
        self.play(FadeIn(feature_vector), GrowArrow(arrow1), TransformFromCopy(feature_vector, encrypted_vector))
        
        math_op = Text("Encrypted Dot Product: E(A) • E(B)", font_size=24, color=YELLOW).shift(DOWN * 1)
        score = CiphertextBlock(label_text="Similarity Score").next_to(math_op, DOWN)
        
        self.play(Write(math_op))
        self.play(TransformFromCopy(encrypted_vector, score))
        self.wait(2)