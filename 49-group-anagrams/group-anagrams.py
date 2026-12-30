class Solution(object):
    def groupAnagrams(self, strs):
        anadict = {}
        for word in strs:
            sortword = "".join(sorted(word))

            if sortword in anadict:
                anadict[sortword].append(word)
            else:
                anadict[sortword] = [word]
        
        return list(anadict.values())
                

        