s=open('sua.py',encoding='utf8').read()
a='''_j=[6,8,10]; M[149].update({nm:[tuple(q) for q in k0[149-24,list(J)]] for nm,J in CH.items() if nm not in M[149]}); M[150]=M[149]; AX[150]=AX[149]; AX[58]=(725,105,275,555); AX[99]=AX[100]=(692,637,1135,375); AX[152]=(1180,870,1700,865)
M[152]=dict(T=[(1135,705),(1075,630),(857,675)],RA=[(1060,675),(1045,840),(1150,900)],LA=[(1120,690),(1105,825),(1225,870)],RL=[(842,690),(700,772),(610,720)],LL=[(925,720),(985,810),(970,930)])
fk = np.array(sorted(M))'''
s=s.replace("fk = np.array(sorted(M))",a,1); open('sua.py','w',encoding='utf8').write(s)
