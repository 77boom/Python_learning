rot13 = {'a':'n', 'b':'o', 'c':'p', 'd':'q', 'e':'r', 'f':'s',
        'g':'t', 'h':'u', 'i':'v', 'j':'w', 'k':'x', 'l':'y',
        'm':'z', 'n':'a', 'o':'b', 'p':'c', 'q':'d', 'r':'e',
        's':'f', 't':'g', 'u':'h', 'v':'i', 'w':'j', 'x':'k',
        'y':'l', 'z':'m', 'A':'N', 'B':'O', 'C':'P', 'D':'Q',
        'E':'R', 'F':'S', 'G':'T', 'H':'U', 'I':'V', 'J':'W',
        'K':'X', 'L':'Y', 'M':'Z', 'N':'A', 'O':'B', 'P':'C',
        'Q':'D', 'R':'E', 'S':'F', 'T':'G', 'U':'H', 'V':'I', 
        'W':'J', 'X':'K', 'Y':'L', 'Z':'M'}

def decode(message, code):
    result = ""    #先定义一个空字符串供存储结果使用
    for ch in message:
        if ch in code:  # 如果message中的characters在code中，返回code[ch]
            result += code[ch]      # 根据定义的不同的result类型，来进行确定输出的结果，如果是定义的数字，int，那么就会累加，如果是string的数字，那结果就是一串数字而非累加的结果
        else:   # 否则，直接返回message中的characters
            result += ch
    return result

msg = "Jnvg, jung qbrf vg unir gb qb jvgu qrrc yrneavat??"
print(decode(msg, rot13))




#### 验证第二次commit
