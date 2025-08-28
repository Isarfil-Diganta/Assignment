import re

def safe_div(a: float, b: float):
    try:
      return a/b
    except:
      return None


def slugify(s: str):
   s = s.lower()
   s = re.sub(r"[^a-z0-9\s-]", "", s)
   s = re.sub(r"\s+", " ", s).strip()
   s = re.sub(r" ","-",s)
   return s 

def median(nums: list[float]):
   length = len(nums)
   
   if length == 0:
      raise ValueError("empty")
   mid = length//2
   nums = sorted(nums)
   if length % 2 == 1: 
        return nums[mid]
   else: 
        return (nums[mid - 1] + nums[mid]) / 2 

print(slugify("wow!!! such---test "))
