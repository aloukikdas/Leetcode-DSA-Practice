public class ProductOfNumbers {
    private List<int> prefix;

    public ProductOfNumbers() {
        prefix = new List<int> { 1 };
    }
    
    public void Add(int num) {
        if (num == 0) {
            prefix = new List<int> { 1 };
        } else {
            prefix.Add(prefix[prefix.Count - 1] * num);
        }
    }
    
    public int GetProduct(int k) {
        int n = prefix.Count;
        if (k >= n) {
            return 0;
        }
        return prefix[n - 1] / prefix[n - 1 - k];
    }
}