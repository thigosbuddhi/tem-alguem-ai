"""Applies the rules of the first two tests, with the four models side by side. See test-3.md."""
import runpy
import run2

run2.MODELS = {"qwen3.5:9b": "56671c2ab938", "ministral-3:8b": "1922accd5827",
               "gemma4-heretic:26b": "f799d4121222"}
runpy.run_module("analyze2", run_name="__main__")
