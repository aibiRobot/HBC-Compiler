from tkinter import filedialog

from compiler.parser.bodymovin_parser import BodymovinParser
from compiler.analyzer.semantic_analyzer import SemanticAnalyzer
from compiler.analyzer.semantic_tree_builder import SemanticTreeBuilder
from compiler.validator.validator import HBCValidator

import tkinter as tk
from tkinter import ttk


class HBCMainWindow:

    def open_json(self):

        filename = filedialog.askopenfilename(title="Open Bodymovin JSON", filetypes=[("JSON files", "*.json")])

        if not filename:
            return

        self.write_log("Loading: " + filename)

        parser = BodymovinParser()

        validator = HBCValidator()

        analyzer = SemanticAnalyzer()

        try:

            project = parser.parse(filename)

            # project = analyzer.analyze(project)

            # self.write_log("Semantic analysis completed.")

            # self.current_project = project

            # self.update_project(project)

            # self.update_layers(project)

            project = analyzer.analyze(project)

            self.write_log("Semantic analysis completed.")

            builder = SemanticTreeBuilder()

            semantic_root = builder.build(project)

            self.semantic_root = semantic_root

            self.current_project = project

            self.update_project(project)

            self.update_semantic_tree(semantic_root)

            result = validator.validate(project)

            self.show_validation_result(result)

            self.write_log("JSON loaded successfully.")

        except Exception as e:

            self.write_log("Error: " + str(e))

    def update_project(self, project):

        self.project_info.config(text=f"""
            Resolution:
            {project.width} x {project.height}

            FPS:
            {project.fps}

            Duration:
            {project.duration:.2f}s

            Layers:
            {len(project.layers)}
            """)

    # def update_layers(self, project):

    def update_semantic_tree(self, root):

        self.tree.delete(*self.tree.get_children())

        for layer in project.layers:

            self.tree.insert("", "end", text=layer.name)

    def update_semantic_tree(self, node, parent=""):

        item = self.tree.insert(parent, "end", text=node.name)

        self.node_map[item] = node

        for child in node.children:

            self.update_semantic_tree(child, item)

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("HBC Compiler v0.1.2 Alpha")

        self.root.geometry("1200x700")

        self.current_project = None

        self.create_ui()

        self.node_map = {}

    def create_ui(self):

        # 顶部工具栏

        toolbar = ttk.Frame(self.root)

        toolbar.pack(fill="x")

        open_btn = ttk.Button(toolbar, text="打开 JSON", command=self.open_json)

        open_btn.pack(side="left", padx=5, pady=5)

        validate_btn = ttk.Button(toolbar, text="Validate")

        validate_btn.pack(side="left", padx=5)

        # 主区域

        main_frame = ttk.Frame(self.root)

        main_frame.pack(fill="both", expand=True)

        # 左侧 Project

        project_frame = ttk.LabelFrame(main_frame, text="Project")

        # project_frame.pack(side="left", fill="y", padx=5, pady=5)

        project_frame.pack(side="left", fill="y", padx=5, pady=5)

        project_frame.configure(width=300)

        project_frame.pack_propagate(False)

        # ttk.Label(project_frame, text="Resolution: ---").pack(anchor="w")

        self.project_info = ttk.Label(project_frame, text="No project loaded", justify="left")

        self.project_info.pack(anchor="w")

        ttk.Label(project_frame, text="FPS: ---").pack(anchor="w")

        # 中间 Tree

        tree_frame = ttk.LabelFrame(main_frame, text="Layer Tree")

        # tree_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        tree_frame.pack(side="left", fill="both", expand=False, padx=5, pady=5)

        tree_frame.configure(width=400)

        tree_frame.pack_propagate(False)

        self.tree = ttk.Treeview(tree_frame)

        # self.tree.pack(fill="both", expand=True)

        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

        self.tree.column("#0", width=350)

        self.tree.bind("<<TreeviewSelect>>", self.layer_selected)

        # 右侧 Inspector

        inspector_frame = ttk.LabelFrame(main_frame, text="Inspector")

        inspector_frame.pack(side="right", fill="y", padx=5, pady=5)

        inspector_frame.configure(width=500)

        inspector_frame.pack_propagate(False)

        self.layer_detail = ttk.Label(inspector_frame, text="No layer selected", justify="left")

        self.layer_detail.pack(anchor="nw", padx=10, pady=10)

        # 底部 Log

        log_frame = ttk.LabelFrame(self.root, text="Log")

        log_frame.pack(fill="x", padx=5, pady=5)

        # Validation Report

        validation_frame = ttk.LabelFrame(self.root, text="Validation Report")

        validation_frame.pack(fill="x", padx=5, pady=5)

        self.validation_text = tk.Text(validation_frame, height=6)

        self.validation_text.pack(fill="x")

        self.log = tk.Text(log_frame, height=8)

        self.log.pack(fill="x")

        self.write_log("HBC Compiler started.")

    def write_log(self, message):

        self.log.insert("end", message + "\n")

    def show_validation_result(self, result):

        self.validation_text.delete("1.0", "end")

        if len(result.messages) == 0:

            self.validation_text.insert("end", "✔ Validation Passed\n")

            return

        for msg in result.messages:

            line = f"{msg.level}: " f"{msg.message}\n"

            self.validation_text.insert("end", line)

    def run(self):

        self.root.mainloop()

    def layer_selected(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        node = self.node_map[selected[0]]

        if node.layer is None:
            return

        layer = node.layer

        self.layer_detail.config(text=f"""
    Name:
    {layer.name}


    Semantic:
    {layer.semantic}


    Category:
    {layer.category}


    Render Order:
    {layer.render_order}


    Bodymovin Type:
    {layer.type}


    Index:
    {layer.index}
    """)
