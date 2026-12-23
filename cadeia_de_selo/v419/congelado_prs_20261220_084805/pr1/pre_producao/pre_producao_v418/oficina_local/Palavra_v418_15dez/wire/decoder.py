"""A standalone one-pass decoder. Its only argument is the byte stream."""


def decode(payload):
    if type(payload) is not bytes or not payload:
        raise ValueError('expected a nonempty byte stream')
    end = len(payload)
    at = 1
    def read():
        nonlocal at
        value = shift = 0
        while at < end:
            octet = payload[at]
            at += 1
            value |= (octet & 127) << shift
            if octet < 128:
                if shift and octet==0:
                    raise ValueError('noncanonical varint')
                return value
            shift += 7
        raise ValueError('truncated varint')

    if payload==bytes([0]):
        # The sender reports UNSAT. No refutation is part of this stream.
        return None,dict(bytes_read=1,frames=0,tails=0,literals=0,flips=0)
    if payload[0]!=1:
        raise ValueError('bad status or trailing bytes')
    n=read()
    if n > end-at:
        raise ValueError('invalid domain size')
    names=[]
    for _ in range(n):
        v=read()
        if not v or (names and names[-1]>=v):
            raise ValueError('bad domain order')
        names.append(v)
    t=read()
    if t>n:
        raise ValueError('excess pivot count')
    word=[False]*n
    frozen=[False]*n
    tails=slots=flips=0
    for _ in range(t):
        token=read()
        i=token>>1
        b=bool(token&1)
        if i>=n or frozen[i]:
            raise ValueError('reused or already referenced pivot')
        frozen[i]=True
        forced=False
        for _ in range(read()):
            tails+=1
            hit=False
            last=-1
            for _ in range(read()):
                token=read()
                j=token>>1
                if not last<j<n or j==i:
                    raise ValueError('bad tail')
                last=j
                frozen[j]=True
                slots+=1
                if word[j]==bool(token&1):
                    hit=True
            if not hit:
                forced=True
        word[i]=b if forced else not b
        flips+=int(forced)
    if at!=end:
        raise ValueError('trailing bytes')
    return dict(zip(names,word)),dict(bytes_read=at,frames=t,tails=tails,literals=slots,flips=flips)
