#!/usr/bin/env python3
"""Test suffix-label TTS mapping only; never generate speech or write project files."""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main():
    # Load this checkout's script explicitly, not a legacy absolute-path copy.
    source = load("single_script", HERE / "single_script.py")
    generator = load("tts_lines_under_test", HERE / "tts_lines.py")
    cases = [
        ("Both use a form of ‘be’ before the -ing form.",
         "Both use a form of ‘be’ before the I, N, G form."),
        ("Use be plus -ing.", "Use be plus I, N, G."),
        ("Use it with -ing.", "Use it with I, N, G."),
        ("These verbs take -ing.", "These verbs take I, N, G."),
        ("So no -ing here.", "So no I, N, G here."),
        ("Name '-ing' and (-ing).", "Name 'I, N, G' and (I, N, G)."),
        ("The -ING form.", "The I, N, G form."),
        ("walking, singing, bringing, spring, thing, king, sing and bring.",
         "walking, singing, bringing, spring, thing, king, sing and bring."),
        ("She is walking. He was bringing a book.",
         "She is walking. He was bringing a book."),
        ("verb-ing, walking-ing, -ingly and --ing stay attached.",
         "verb-ing, walking-ing, -ingly and --ing stay attached."),
        ("The ing form stays noncanonical text.", "The ing form stays noncanonical text."),
        ("Add -ed; say the -ed ending.", "Add -ed; say the -ed ending."),
        ("add -ed", "add ed"),
        ("K S Lo in Tsing Yi in 2013 and in 2008.",
         "K S Low in Ching Yee in twenty thirteen and in two thousand and eight."),
        ("Look! Is, read, was,", "Look! Is, red, was,"),
        ("gives, saves and live:", "gives, saves and liv:"),
        ("Read and was: finished", "Red and was: finished"),
    ]
    for text, expected in cases:
        actual = generator.tts(text)
        assert actual == expected, (text, actual, expected)
        remapped = actual
        for label, spoken in generator.SUFFIX_LABEL_PRONUNCIATION:
            remapped = label.sub(spoken, remapped)
        assert remapped == actual, ("suffix mapping not idempotent", actual)

    before = repr((source.WRAP, source.S))
    generated = generator.lines()
    assert repr((source.WRAP, source.S)) == before, "generator mutated approved source data"
    expected_approved = {"L1_intro": dict((w[0], w[2]) for w in source.WRAP)["L1"],
                         "L2_transition": "Nice one! Now, let's move on to the next part!",
                         "L3_outro": dict((w[0], w[2]) for w in source.WRAP)["L3"]}
    expected_approved.update({f"S{s[0].replace('.', '_')}": s[3]
                              for s in source.S if s[0] != "T"})
    assert len(generated) == len(expected_approved)
    for line in generated:
        assert line["approved"] == expected_approved[line["id"]], line
        assert line["text"] == generator.tts(line["approved"]), line
        assert set(line) == {"id", "text", "approved", "style"}, line
    assert not any("-ing" in old for old, _ in generator.RESPELL), "old suffix fallback remains"
    print(f"PASS: {len(cases)} text cases, idempotence, {len(generated)} approved lines unchanged; no media generated.")


if __name__ == "__main__":
    main()
