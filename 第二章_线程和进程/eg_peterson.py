# bool flag[2]={false,false};

# int turn=0;
# 在 Peterson 算法中，进程在不能进入临界区时会执行类似：

# while (对方想进 且 轮到对方) 一直检查


"""
code
"""
# //p1进程

# flag[0]=true;

# turn=1;

# while(flag[1]&&turn==1);

# critical section;

# flag[0]=false;

# remainder section;

# //p2进程

# flag[1]=true;

# turn=0;

# while(flag[0]&&turn==0);

# critical section;

# flag[1]=false;

# remainder section;