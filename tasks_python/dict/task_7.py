'''
На вход программе подается список стран и городов каждой страны. Затем даны названия городов. Напишите программу, которая для каждого города выводит, в какой стране он находится.
'''
#code
world={i[0]:i[1:] for _ in range(int(input())) for i in [input().split()]}
[print(key) for _ in range(int(input())) for s in [input()] for key,value in world.items() if s in value]
