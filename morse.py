import string,itertools
marks=dict(zip(string.ascii_uppercase+string.digits,'.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --.. ----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----.'.split()))
decode={v:k for k,v in marks.items()}
def encode(word,letters='|',words='/'):
 return words.join(letters.join(marks[c] for c in w) for w in word.upper().split())
def timing(word):
 return '0000000'.join('000'.join('0'.join('111' if c=='-' else '1' for c in marks[t]) for t in w) for w in word.upper().split())
if __name__=='__main__':
 for s in ("Out with the old","in with the new","Happy new year","good","bye","hello","hello world","auld lang syne","twenty","twenty six","twenty seven","shadow","boxing","boxing day","Boxing day is","Time flies","Jane Street","Tic","tac","toe","give","think outside the box","old ideas","new ones","so long","thank you","merry christmas","and a happy new year","well done","one","two","three","four","five","puzzle","puzzles"):
  x=encode(s)
  print(s, len(timing(s)),len(x),len(x.replace('|','').replace('/','')),str(x))
