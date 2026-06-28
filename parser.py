import sys
def lexer(text):
    tokens = []
    i=0
    while i<len(text):
        if text[i].isspace():
            i=i+1

        elif text[i] == "{":
            tokens.append("LEFT_BRACE")
            i=i+1

        elif text[i] == "}":
            tokens.append("RIGHT_BRACE")
            i=i+1

        elif text[i]=='"':
            i=i+1
            while i<len(text) and text[i]!='"':
                i=i+1
                
            if i>=len(text):
                return None
            tokens.append("STRING")
            i=i+1

        elif text[i]==":":
            tokens.append("COLON")
            i=i+1

        elif text[i]==',':
            tokens.append("COMMA")
            i=i+1

        elif text[i:i+4]=='true':
            tokens.append("TRUE")
            i=i+4

        elif text[i:i+5]=='false':
            tokens.append("FALSE")
            i=i+5

        elif text[i:i+4]=='null':
            tokens.append("NULL")
            i=i+4

        elif text[i].isdigit():
            while i<len(text) and text[i].isdigit():
                i=i+1
            tokens.append("NUMBER")

        else:
            return None
        
    return tokens

def parser(tokens2):
    if len(tokens2)<2:
        return False
    if tokens2[0]!="LEFT_BRACE":
        return False
    if tokens2[-1]!="RIGHT_BRACE":
        return False
    i=1
    while i<len(tokens2)-1:
        if tokens2[i]!="STRING":
            return False
        if i+1>=len(tokens2):
            return False
        if tokens2[i+1]!="COLON":
            return False
        if i+2>=len(tokens2):
            return False
        if tokens2[i+2] not in [
            "STRING",
            "TRUE",
            "FALSE",
            "NULL",
            "NUMBER"
        ]:
            return False
        i=i+3
        if i==len(tokens2)-1:
            break
        if tokens2[i]!="COMMA":
            return False
        i=i+1
    return True
 

if len(sys.argv)!=2:
    sys.exit(1)
with open(sys.argv[1],"r") as f:
    content = f.read().strip()
tokens1 = lexer(content)
if tokens1 is not None and parser(tokens1):
    print("Valid json")
    sys.exit(0)
else:
    print("Invalid json")
    sys.exit(1)




