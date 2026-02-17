"""SD card helper snippets."""

from . import headers


def SD():
    from types import SimpleNamespace
    headers.add('SD.h')
    snippet = [""]

    def begin(cs_pin):
        snippet[0] += f"SD.begin({cs_pin});\n"
        return ns

    def open(filename, mode='FILE_WRITE'):
        snippet[0] += f"File f = SD.open(\"{filename}\", {mode});\n"
        return ns

    def write(text):
        snippet[0] += f"f.print({text});\n"
        return ns

    def close():
        snippet[0] += "f.close();\n"
        return ns

    def exists(filename, varname=None):
        if varname:
            snippet[0] += f"bool {varname} = SD.exists(\"{filename}\");\n"
        else:
            snippet[0] += f"SD.exists(\"{filename}\");\n"
        return ns

    def remove(filename):
        snippet[0] += f"SD.remove(\"{filename}\");\n"
        return ns

    def mkdir(dirname):
        snippet[0] += f"SD.mkdir(\"{dirname}\");\n"
        return ns

    def readFile(filename, varname="s"):
        snippet[0] += f"String {varname} = \"\";\nFile f = SD.open(\"{filename}\");\nwhile(f.available()) {{ {varname} += (char)f.read(); }}\nf.close();\n"
        return ns

    def list(dirpath='/'):
        snippet[0] += f"File dir = SD.open(\"{dirpath}\");\nwhile(true) {{ File entry = dir.openNextFile(); if(!entry) break; Serial.println(entry.name()); entry.close(); }}\ndir.close();\n"
        return ns

    def readLinesPrint(filename):
        snippet[0] += (
            f"File f = SD.open(\"{filename}\");\n"
            "String __line = \"\";\n"
            "while(f.available()) { char c = f.read(); if(c=='\\n') { Serial.println(__line); __line = \"\"; } else { __line += c; } }\n"
            "if(__line.length()>0) Serial.println(__line);\n"
            "f.close();\n"
        )
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, open=open, write=write, close=close,
                        exists=exists, remove=remove, mkdir=mkdir,
                        readFile=readFile, list=list, readLinesPrint=readLinesPrint, ret=ret)
    return ns
