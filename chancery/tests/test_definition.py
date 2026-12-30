from chancery.testapi import Definition


def test_comment_does_not_hide_command_without_arguments():
    snippet = Definition("type", "Enter text", "type_string", "hello", {})
    assert snippet.all(include_args=False) == '# Enter text\ntype_string("hello");\n'


def test_commented_snippet_still_includes_syntax_by_default():
    snippet = Definition("wait", "Wait a bit", "sleep", "5", {})
    assert snippet.all() == "# Wait a bit\nsleep(5);\n"
