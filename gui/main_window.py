import tkinter as tk
from tkinter import ttk


class HBCMainWindow:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title(
            "HBC Compiler v0.1.0 Alpha"
        )

        self.root.geometry(
            "1200x700"
        )


        self.create_ui()


    def create_ui(self):

        # 顶部工具栏

        toolbar = ttk.Frame(
            self.root
        )

        toolbar.pack(
            fill="x"
        )


        open_btn = ttk.Button(
            toolbar,
            text="Open JSON"
        )

        open_btn.pack(
            side="left",
            padx=5,
            pady=5
        )


        validate_btn = ttk.Button(
            toolbar,
            text="Validate"
        )

        validate_btn.pack(
            side="left",
            padx=5
        )


        # 主区域

        main_frame = ttk.Frame(
            self.root
        )

        main_frame.pack(
            fill="both",
            expand=True
        )


        # 左侧 Project

        project_frame = ttk.LabelFrame(
            main_frame,
            text="Project"
        )

        project_frame.pack(
            side="left",
            fill="y",
            padx=5,
            pady=5
        )


        ttk.Label(
            project_frame,
            text="Resolution: ---"
        ).pack(
            anchor="w"
        )


        ttk.Label(
            project_frame,
            text="FPS: ---"
        ).pack(
            anchor="w"
        )


        # 中间 Tree

        tree_frame = ttk.LabelFrame(
            main_frame,
            text="Layer Tree"
        )

        tree_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )


        self.tree = ttk.Treeview(
            tree_frame
        )

        self.tree.pack(
            fill="both",
            expand=True
        )


        # 右侧 Inspector

        inspector_frame = ttk.LabelFrame(
            main_frame,
            text="Inspector"
        )

        inspector_frame.pack(
            side="right",
            fill="y",
            padx=5,
            pady=5
        )


        ttk.Label(
            inspector_frame,
            text="Select Layer"
        ).pack()


        # 底部 Log

        log_frame = ttk.LabelFrame(
            self.root,
            text="Log"
        )

        log_frame.pack(
            fill="x",
            padx=5,
            pady=5
        )


        self.log = tk.Text(
            log_frame,
            height=8
        )

        self.log.pack(
            fill="x"
        )


        self.write_log(
            "HBC Compiler started."
        )


    def write_log(self,message):

        self.log.insert(
            "end",
            message+"\n"
        )


    def run(self):

        self.root.mainloop()