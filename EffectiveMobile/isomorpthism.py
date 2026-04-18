# def is_isomorphic(s: str, t: str):
#     if len(s) != len(t):
#         return False
#     s_dictionary = {}
#     for i in range(len(s)):
#         if s[i] not in s_dictionary.keys():
#             if t[i] not in s_dictionary.values():
#                 s_dictionary.update({s[i]: t[i]})
#             else:
#                 return False
#         else:
#             if t[i] != s_dictionary.get(s[i]):
#                 return False
#     return True
#
#
#     return True

def is_isomorphic(s: str, t: str) -> bool:
    return len(s) == len(t) and len(set(zip(s, t))) == len(set(s)) == len(set(t))

s = 'paper'
t = 'title'

print(is_isomorphic(s, t))

for s, t in [
    ["кокос", "маман"],
    ["кокос", ",банан"],
    ["банан", "fotot"],]:
    print(is_isomorphic(s, t))

for p in zip("123", "231"):
    print(p)