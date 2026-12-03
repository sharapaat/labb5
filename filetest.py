fin = open('mailbox.txt', 'r')
fout = open('output.txt', 'w')
name_list = []
for line in fin:
    if line.startswith('From:'):
        newline = line.split('@')[0].split()[1]
        if newline not in name_list:
            name_list.append(newline)
name_list.sort()
for name in name_list:
    fout.write(name + '\n')
print(name_list)
fin.close()
fout.close()