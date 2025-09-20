from collections import Counter

text = """
    Python is a powerful programming language. 
    It is used in data science, web development, automation, and many other fields!
    PYTHON is easy to learn, yet very versatile.
"""
text.strip()
text = text.lower()
text = text.replace('!','.')
text1 = text.split('.')
pr1 = text1[0].strip()
pr2 = text1[1].strip()
pr3 = text1[2].strip()
a1 = pr1.split(' ')
cnt = a1.count('python')
print(pr1.startswith('python'), pr1.endswith('language'))
print(len(text), text.count('a'), text.find('data'))
plus = pr1 + pr2 + pr3
plusminus = '-'.join(pr1 + pr2 + pr3)
print(plusminus)
print(Counter(plus))
text = pr1 + pr2 + pr3
def clean_text(text):
    text = text.replace('.','').replace('.','').replace(',','')
    text = text.strip()
    text = text.lower()
    return text
print(clean_text(text))