'''
Тимур записал телефоны всех своих друзей, чтобы автоматизировать поиск нужного номера.
'''
#code
telephone={}
[telephone.setdefault(k.lower(),[]).append(v) for _ in range(int(input())) for v,k in [input().split()]]
[print(*telephone.get(input().lower(),['абонент не найден'])) for _ in range(int(input()))]

