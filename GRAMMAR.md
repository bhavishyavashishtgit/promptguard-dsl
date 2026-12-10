# PromptGuard DSL grammar

The notation below describes the syntactic shape. Constraints such as exactly one input/output and unique checks are validated semantically by the interpreter.

```ebnf
program        = suite_header, newline, { line_item, newline }, closing_brace ;
suite_header   = optional_whitespace, "suite", required_whitespace,
                 quoted_name, optional_whitespace, "{" ;
statement      = input_statement | output_statement | expect_statement ;
input_statement  = optional_whitespace, "input", required_whitespace,
                   quoted_path, optional_whitespace ;
output_statement = optional_whitespace, "output", required_whitespace,
                   quoted_path, optional_whitespace ;
expect_statement = optional_whitespace, "expect", required_whitespace,
                   check_identifier, optional_whitespace ;
closing_brace  = optional_whitespace, "}" ;

quoted_name    = '"', name_character, { name_character }, '"' ;
quoted_path    = '"', path_character, { path_character }, '"' ;
check_identifier = lowercase_or_underscore, { lowercase_or_underscore } ;
line_item      = blank_line | comment_line | statement ;
blank_line     = optional_whitespace ;
comment_line   = optional_whitespace, "#", { any_character_except_newline } ;
optional_whitespace = { whitespace_character } ;
required_whitespace = whitespace_character, { whitespace_character } ;
whitespace_character = ? Unicode whitespace recognized by Python str.strip() ? ;
any_character_except_newline = ? any character except a line boundary recognized by Python str.splitlines() ? ;
newline        = ? a line boundary recognized by Python str.splitlines() ? ;
```

The parser strips leading and trailing whitespace from each line, ignores blank lines, and treats a line as a comment when its first non-whitespace character is `#` (including a `#` in column zero). Inline comments and escaped quotes are not supported. `lowercase_or_underscore` is one lowercase ASCII letter or `_`. `name_character` excludes `"` and newlines; a name is 1-100 characters. `path_character` excludes `"` and newlines; a path is 1-200 characters and is further restricted by fixture-path validation. A check identifier is 1-60 characters and must name a supported check. The complete source is at most 10,000 characters.

Semantic requirements: exactly one `input`, exactly one `output`, at least one distinct supported `expect` check, and one final closing brace. The suite header and closing brace must be the first and last non-comment, non-blank lines respectively.
