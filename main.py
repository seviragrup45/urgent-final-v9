# The printer explains itself, orange light blinking.
import os

LINE = 'I jammed on page 9 of urgent_FINAL_v9 at 11:58 p.m. because I refuse to die for a file that will have a v10 by morning.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as handle:
    handle.write(LINE + '\n')
