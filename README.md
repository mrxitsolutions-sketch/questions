# Random Questions Generator

**MRX IT SOLUTIONS** · Education & tools

A desktop app that turns a question bank into printable papers for a class or subject.

The Python interface imports questions and groups them by type in SQLite. The generator selects questions and builds a PDF in ReportLab using the chosen page size and typography.

[Case study (PDF)](questions-case-study.pdf)

## Try the demo

The sample uses the Python standard library and invented input.

```sh
python demo.py --count 3 --seed 5
```
