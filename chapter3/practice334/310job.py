job = ['PLD','GNB','MCH','DNC','BLM','RDM','WHM','SGE']
print("这是原始列表:")
print(job)

print("\n这是按首字母排序:")
print(sorted(job))

print("\n这是按反向首字母排序:")
print(sorted(job,reverse=True))

print("\n这又是原始列表:")
print(job)

job.reverse()
print("\n我把列表顺序反转了")
print(job)

job.reverse()
print("\n我又反转回去了")
print(job)

print('\n我把列表永久按首字母排序了:')
job.sort()
print(job)

print("\n我又把列表永久反向首字母排序了:")
job.sort(reverse=True)
print(job)

print("\n现在这个列表是长这个样子的:")
print(job)