# flags: --minimum-version=3.12
x = f"foo"
x = f'foo'
x = f"""foo"""
x = f'''foo'''

# Uppercase F prefix (Black normalizes to lowercase)
x = F"bar"
x = F'baz'
x = F"""qux"""
x = F'''{x}'''
x = F"{y + 1}"

# Triple single quotes with expressions
x = f'''bar {2 + 2} baz'''
x = f'''multi
line {x} content'''
x = f"foo {{ bar {{ baz"
x = f"foo {{ {2 + 2}bar {{ baz"
x = f'foo {{ {2 + 2}bar {{ baz'
x = f"""foo {{ {2 + 2}bar {{ baz"""
x = f'''foo {{ {2 + 2}bar {{ baz'''

# edge case: FSTRING_MIDDLE containing only whitespace should not be stripped
x = f"{a} {b}"

# Empty f-strings
f""
f''
f""""""
f''''''

# Adjacent expressions (no text between)
f"{a}{b}"
f"{a}{b}{c}"
f'''{x}{y}'''

x = f"foo {
    2 + 2
} bar baz"

# Multi-line with explicit newline escapes
f"line1\n{x}\nline2"
f"start\n{a + b}\nmiddle\n{c}\nend"
f"""{x}\n{y}"""

x = f"foo {{ {"a  {2 + 2}  b"}bar {{ baz"
x = f"foo {{ {f'a  {2 + 2}  b'}bar {{ baz"
x = f"foo {{ {f"a  {2 + 2}  b"}bar {{ baz"

x = f"foo {{ {f'a  {f"a  {2 + 2}  b"}  b'}bar {{ baz"
x = f"foo {{ {f"a  {f"a  {2 + 2}  b"}  b"}bar {{ baz"

# Complex brace patterns - mixed literal and expression braces
f"{x} {{ {y} }}"
f"{{ {{ {a} }} }}"
f"text {{ {b} }} more {{ {c} }} end"


x = """foo {{ {2 + 2}bar
baz"""


x = f"""foo {{ {2 + 2}bar {{ baz"""

x = f"""foo {{ {
    2 + 2
}bar {{ baz"""


x = f"""foo {{ {
    2 + 2
}bar
baz"""

x = f"""foo {{ a
    foo {2 + 2}bar {{ baz

    x = f"foo {{ {
        2 + 2  # comment
    }bar"

    {{ baz

    }} buzz

    {print("abc" + "def"
)}
abc"""

# edge case: end triple quotes at index zero
f"""foo {2+2} bar
"""

f' \' {f"'"} \' '
f" \" {f'"'} \" "

x = f"a{2+2:=^72}b"
x = f"a{2+2:x}b"

# Format type specifiers
f"{42:b}"  # binary
f"{42:o}"  # octal
f"{3.14:f}"  # float
f"{1000:e}"  # exponential
f"{1000:g}"  # general
f"{1000:E}"  # uppercase exponential
f"{1000:G}"  # uppercase general
f"{100:c}"  # character
f"{3.14159:.2f}"  # precision
f"{42:05d}"  # zero padding
f"{x:>10}"  # right align
f"{x:<10}"  # left align
f"{x:^10}"  # center align
f"{-42:+d}"  # sign
f"{42: d}"  # space for positive
f"{255:#x}"  # alternate form (hex with 0x)
f"{42:+010d}"  # sign with zero padding
f"{1234567.89:,.2f}"  # thousands separator

# Mixed format specs with conversions
f"{x!r:>10}"  # conversion + alignment
f"{x!s:<20}"  # conversion + left align

rf'foo'
rf'{foo}'

# Raw f-string prefix case combinations (Black normalizes to rf or Rf)
RF"test1"
RF'{x}'
Fr"test2"
Fr'{y}'
fR"test3"
fR'{z}'
Rf"test4"
Rf'{a}'

f"{x:{y}d}"

x = f"a{2+2:=^{x}}b"
x = f"a{2+2:=^{foo(x+y**2):something else}}b"
x = f"a{2+2:=^{foo(x+y**2):something else}one more}b"
f'{(abc:=10)}'

f"""This is a really long string, but just make sure that you reflow fstrings {
    2+2:d
}"""
f"This is a really long string, but just make sure that you reflow fstrings correctly {2+2:d}"

f"{2+2=}"
f"{2+2    =    }"
f"{     2      +     2    =    }"

f"""foo {
    datetime.datetime.now():%Y
%m
%d
}"""

f"{
X
!r
}"

raise ValueError(
                "xxxxxxxxxxxIncorrect --line-ranges format, expect START-END, found"
                f" {lines_str!r}"
            )

# Conversion specifiers: !s and !a
f"{x!s}"
f"{x!a}"
f"{lines_str!s}"
f"{lines_str!a}"
f"""multi-line
{value!s}
test"""
f"{obj!a:>10}"

f"`escape` only permitted in {{'html', 'latex', 'latex-math'}}, \
got {escape}"

x = f'\N{GREEK CAPITAL LETTER DELTA} \N{SNOWMAN} {x}'

# Unicode and hex escapes
f"\u0041{x}"
f"{x}\u0041"
f"\x41{x}\x42"
f"\u03B1{value}\u03C9"

fr'\{{\}}'

f"""
    WITH {f'''
    {1}_cte AS ()'''}
"""

value: str = f'''foo
'''

log(
    f"Received operation {server_operation.name} from "
    f"{self.writer._transport.get_extra_info('peername')}",  # type: ignore[attr-defined]
    level=0,
)

f"{1:{f'{2}'}}"
f'{1:{f'{2}'}}'
f'{1:{2}d}'

f'{{\\"kind\\":\\"ConfigMap\\",\\"metadata\\":{{\\"annotations\\":{{}},\\"name\\":\\"cluster-info\\",\\"namespace\\":\\"amazon-cloudwatch\\"}}}}'

f"""{'''
'''}"""

f"{'\''}"
f"{f'\''}"

f'{1}\{{'
f'{2} foo \{{[\}}'
f'\{3}'
rf"\{"a"}"

# F-string concatenation (implicit string concatenation)
f"foo" f"bar"
f"foo" "bar"
"foo" f"bar"
f"a" f"b" f"c"
f'x' f"y"
f"""multi
line""" f"single"
(
    f"first"
    f"second"
)

# output

x = f"foo"
x = f"foo"
x = f"""foo"""
x = f"""foo"""

# Uppercase F prefix (Black normalizes to lowercase)
x = f"bar"
x = f"baz"
x = f"""qux"""
x = f"""{x}"""
x = f"{y + 1}"

# Triple single quotes with expressions
x = f"""bar {2 + 2} baz"""
x = f"""multi
line {x} content"""
x = f"foo {{ bar {{ baz"
x = f"foo {{ {2 + 2}bar {{ baz"
x = f"foo {{ {2 + 2}bar {{ baz"
x = f"""foo {{ {2 + 2}bar {{ baz"""
x = f"""foo {{ {2 + 2}bar {{ baz"""

# edge case: FSTRING_MIDDLE containing only whitespace should not be stripped
x = f"{a} {b}"

# Empty f-strings
f""
f""
f""""""
f""""""

# Adjacent expressions (no text between)
f"{a}{b}"
f"{a}{b}{c}"
f"""{x}{y}"""

x = f"foo {
    2 + 2
} bar baz"

# Multi-line with explicit newline escapes
f"line1\n{x}\nline2"
f"start\n{a + b}\nmiddle\n{c}\nend"
f"""{x}\n{y}"""

x = f"foo {{ {"a  {2 + 2}  b"}bar {{ baz"
x = f"foo {{ {f'a  {2 + 2}  b'}bar {{ baz"
x = f"foo {{ {f"a  {2 + 2}  b"}bar {{ baz"

x = f"foo {{ {f'a  {f"a  {2 + 2}  b"}  b'}bar {{ baz"
x = f"foo {{ {f"a  {f"a  {2 + 2}  b"}  b"}bar {{ baz"

# Complex brace patterns - mixed literal and expression braces
f"{x} {{ {y} }}"
f"{{ {{ {a} }} }}"
f"text {{ {b} }} more {{ {c} }} end"


x = """foo {{ {2 + 2}bar
baz"""


x = f"""foo {{ {2 + 2}bar {{ baz"""

x = f"""foo {{ {
    2 + 2
}bar {{ baz"""


x = f"""foo {{ {
    2 + 2
}bar
baz"""

x = f"""foo {{ a
    foo {2 + 2}bar {{ baz

    x = f"foo {{ {
        2 + 2  # comment
    }bar"

    {{ baz

    }} buzz

    {print("abc" + "def"
)}
abc"""

# edge case: end triple quotes at index zero
f"""foo {2+2} bar
"""

f' \' {f"'"} \' '
f" \" {f'"'} \" "

x = f"a{2+2:=^72}b"
x = f"a{2+2:x}b"

# Format type specifiers
f"{42:b}"  # binary
f"{42:o}"  # octal
f"{3.14:f}"  # float
f"{1000:e}"  # exponential
f"{1000:g}"  # general
f"{1000:E}"  # uppercase exponential
f"{1000:G}"  # uppercase general
f"{100:c}"  # character
f"{3.14159:.2f}"  # precision
f"{42:05d}"  # zero padding
f"{x:>10}"  # right align
f"{x:<10}"  # left align
f"{x:^10}"  # center align
f"{-42:+d}"  # sign
f"{42: d}"  # space for positive
f"{255:#x}"  # alternate form (hex with 0x)
f"{42:+010d}"  # sign with zero padding
f"{1234567.89:,.2f}"  # thousands separator

# Mixed format specs with conversions
f"{x!r:>10}"  # conversion + alignment
f"{x!s:<20}"  # conversion + left align

rf"foo"
rf"{foo}"

# Raw f-string prefix case combinations (Black normalizes to rf or Rf)
Rf"test1"
Rf"{x}"
rf"test2"
rf"{y}"
Rf"test3"
Rf"{z}"
Rf"test4"
Rf"{a}"

f"{x:{y}d}"

x = f"a{2+2:=^{x}}b"
x = f"a{2+2:=^{foo(x+y**2):something else}}b"
x = f"a{2+2:=^{foo(x+y**2):something else}one more}b"
f"{(abc:=10)}"

f"""This is a really long string, but just make sure that you reflow fstrings {
    2+2:d
}"""
f"This is a really long string, but just make sure that you reflow fstrings correctly {2+2:d}"

f"{2+2=}"
f"{2+2    =    }"
f"{     2      +     2    =    }"

f"""foo {
    datetime.datetime.now():%Y
%m
%d
}"""

f"{
X
!r
}"

raise ValueError(
    "xxxxxxxxxxxIncorrect --line-ranges format, expect START-END, found"
    f" {lines_str!r}"
)

# Conversion specifiers: !s and !a
f"{x!s}"
f"{x!a}"
f"{lines_str!s}"
f"{lines_str!a}"
f"""multi-line
{value!s}
test"""
f"{obj!a:>10}"

f"`escape` only permitted in {{'html', 'latex', 'latex-math'}}, \
got {escape}"

x = f"\N{GREEK CAPITAL LETTER DELTA} \N{SNOWMAN} {x}"

# Unicode and hex escapes
f"\u0041{x}"
f"{x}\u0041"
f"\x41{x}\x42"
f"\u03b1{value}\u03c9"

rf"\{{\}}"

f"""
    WITH {f'''
    {1}_cte AS ()'''}
"""

value: str = f"""foo
"""

log(
    f"Received operation {server_operation.name} from "
    f"{self.writer._transport.get_extra_info('peername')}",  # type: ignore[attr-defined]
    level=0,
)

f"{1:{f'{2}'}}"
f"{1:{f'{2}'}}"
f"{1:{2}d}"

f'{{\\"kind\\":\\"ConfigMap\\",\\"metadata\\":{{\\"annotations\\":{{}},\\"name\\":\\"cluster-info\\",\\"namespace\\":\\"amazon-cloudwatch\\"}}}}'

f"""{'''
'''}"""

f"{'\''}"
f"{f'\''}"

f"{1}\{{"
f"{2} foo \{{[\}}"
f"\{3}"
rf"\{"a"}"

# F-string concatenation (implicit string concatenation)
f"foo" f"bar"
f"foo" "bar"
"foo" f"bar"
f"a" f"b" f"c"
f"x" f"y"
f"""multi
line""" f"single"
(f"first" f"second")