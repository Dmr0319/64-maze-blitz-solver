import sys,os,glob
def solve(data):
    lines=data.splitlines()
    if not lines:return ""
    t=int(lines[0]);i=1;out=[]
    for _ in range(t):
        R,C=map(int,lines[i].split());i+=1
        g=lines[i:i+R];i+=R
        flat="".join(g);s=flat.find("S");e=flat.find("E")
        dist=[-1]*(R*C);dist[s]=0;q=[s];head=0;ans=-1
        while head<len(q):
            x=q[head];head+=1
            if x==e:ans=dist[x];break
            d=dist[x]+1;col=x%C
            for y in (x-C,x+C,x-1 if col else -1,x+1 if col<C-1 else -1):
                if 0<=y<R*C and dist[y]<0 and flat[y]!="#":
                    dist[y]=d;q.append(y)
        out.append(str(ans if ans>=0 else dist[e]))
    return "\n".join(out)+"\n"
def main():
    ins=sorted(glob.glob("/input/*.in"))
    if ins:
        os.makedirs("/output",exist_ok=True)
        for p in ins:
            o="/output/"+os.path.basename(p)[:-3]+".out"
            open(o,"w").write(solve(open(p).read()))
    else:
        sys.stdout.write(solve(sys.stdin.read()))
if __name__=="__main__":main()
