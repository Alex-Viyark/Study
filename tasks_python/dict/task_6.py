'''
Вам дан словарь, состоящий из пар слов-синонимов. Повторяющихся слов в словаре нет. Напишите программу, которая для одного данного слова определяет его синоним.
'''
#code
res={k:v for _ in range(int(input())) for k,v in [input().split()]}
res.update({v:k for k,v in res.items()})
print(res[input()])


