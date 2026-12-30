*** Variables ***
${MY_VAR}  1
${MY VAR}  2
${MYVAR}   3
${MY_VAR}  4
${MY VAR}  5
${MY VAR}  6
${MYVAR}   7
${MY_VAR}  8
${MYVAR}   9
${MY_VAR}  10
${MY_VAR}
...         11
${MY_VAR}
...         12
 ${VAR}  1
 @{VAR3}  a
 ...      b
 ...      c
...      d
@{VAR4}  a
...      1
 ...     2

${MY_VAR${VAR}}  11
${MY VAR${VAR}}  11
${${VAR}MY VAR${VAR}}  11
${${VAR${VAR}}MY VAR${VAR}}  11
${@{VAR}[1]MY_VAR&{var.param}}  11
${${VAR${VAR}}MY_VAR}  11
${${VAR}MY_VAR}  11
${${VAR}MY_VAR${VAR}}  11
${@{VAR}[1]MY_VAR}  11
${@{VAR}[1]my_var&{var.param}}  11

${it        is not closed

*** Test Cases ***
Test
    Pass
