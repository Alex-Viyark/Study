'''
Напишите программу для расшифровки секретного слова методом частотного анализа.
'''
#code
s=input()
ds={i:s.count(i) for i in set(s)}
d={int(k):v for _ in range(int(input())) for v,k in [input().split(': ')]}
print(''.join(d[ds[i]] for i in s))

