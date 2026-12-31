import stories27 as S,numpy as np,sys
for n in map(int,sys.argv[1:]):S.music(S.A(n)[2],S.total(n),S.P+f'wav/S{n:02d}.wav');print(n,S.total(n)/30)
