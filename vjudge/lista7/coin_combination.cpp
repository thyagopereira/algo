#include <iostream>
#include <vector>
using namespace std;

const int MOD = 1e9 + 7;

int main() {
    int n, x;
    cin >> n >> x;

    vector<int> moedas(n);
    for (int i = 0; i < n; ++i) {
        cin >> moedas[i];
    }

    vector<int> dp(x + 1, 0);
    dp[0] = 1;

    for (int i = 1; i <= x; ++i) {
        for (int m : moedas) {
            if (i >= m) {
                dp[i] = (dp[i] + dp[i - m]) % MOD;
            }
        }
    }

    cout << dp[x] << '\n';
    return 0;
}
