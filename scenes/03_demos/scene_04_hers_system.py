from manim import *
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from library.ehe_primitives import CiphertextBlock

class HERSSystem(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene04.mp3")
        
        title = Text("HERS: Encrypted Representation Search", font_size=36).to_edge(UP)
        self.play(Write(title))
        
        # 1. Khởi tạo Query và Database
        query = CiphertextBlock(label_text="Encrypted Query").shift(LEFT * 4)
        
        db_title = Text("Encrypted Database", font_size=24).shift(RIGHT * 3 + UP * 2.5)
        db_entries = VGroup(*[CiphertextBlock(label_text=f"Face {i}") for i in range(1, 5)])
        db_entries.arrange(DOWN, buff=0.2).next_to(db_title, DOWN)
        
        self.play(FadeIn(query))
        self.play(Write(db_title), FadeIn(db_entries, lag_ratio=0.1))
        self.wait(1)
        
        # 2. Hiệu ứng tìm kiếm song song
        search_arrows = VGroup()
        for entry in db_entries:
            arrow = Arrow(query.get_right(), entry.get_left(), color=YELLOW)
            search_arrows.add(arrow)
            
        parallel_label = Text("Parallel Search", color=YELLOW, font_size=28).shift(DOWN * 3)
        
        self.play(Write(parallel_label))
        self.play(GrowArrow(search_arrows), run_time=1.5)
        self.play(Indicate(db_entries, color=GREEN, scale_factor=1.05))
        self.wait(2)