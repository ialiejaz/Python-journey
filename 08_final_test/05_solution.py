a,b = map(int,input().split())
grid = [input()[:b] for _ in range(a)]

def clean_chr(ch):
  return (ch.isalnum() and ch) or " "

def clean_column(s):
  return (s and (clean_chr(s[0]) + clean_column(s[1:]))) or ""

def sort_grid(cols,total_cols):
  return(
    cols < total_cols
    and
    (
      clean_column("".join(row[cols] for row in grid)) + sort_grid(cols + 1,total_cols)
    )
  ) or ""

print(sort_grid(0,b))