def windows(text, size, overlap):
    if size < 1 or not 0 <= overlap < size: raise ValueError('require 0 <= overlap < size')
    out=[]; start=0
    while start < len(text):
        end=min(len(text), start+size)
        out.append({'start':start, 'end':end, 'text':text[start:end]})
        if end == len(text): break
        start=end-overlap
    return out
