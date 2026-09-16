class Solution(object):

  def numberOfSets(self, n, k):
    """
    :type n: int
    :type k: int
    :rtype: int
    """
    MOD = 10**9 + 7
    total_n = n + k - 1
    r = 2 * k
    if r > total_n:
      return 0
    if r > total_n - r:
      r = total_n - r
    numerator = 1
    denominator = 1
    for i in xrange(1, r + 1):
      numerator = (numerator * (total_n - i + 1)) % MOD
      denominator = (denominator * i) % MOD
    return (numerator * pow(denominator, MOD - 2, MOD)) % MOD