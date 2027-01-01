// Exact DP: subsets X of {x >= 9 : x | 27720, x^2 <= B} with sum 27720/x = 27720
// (equivalently sum 1/x = 1). dp[r] is a bitset of attainable sums of squares
// using reciprocal numerator r = sum 27720/x. Output: coverage of [87179, B],
// last gap <= B, and SHA-256-like FNV-1a hash of the coverage bitset bytes
// (little-endian bit order, matching verify.py's integer bitmask).
#include <bits/stdc++.h>
using namespace std;
int main(int argc, char** argv) {
    long long B = argc > 1 ? atoll(argv[1]) : 378367;
    const long long N = 27720;
    const int T = 9;
    vector<int> xs;
    for (int x = T; 1LL * x * x <= B; x++) if (N % x == 0) xs.push_back(x);
    int W = (int)((B + 64) / 64);
    vector<vector<unsigned long long>> dp(N + 1, vector<unsigned long long>(W, 0));
    dp[0][0] = 1ULL;
    for (int x : xs) {
        int w = (int)(N / x);
        int s = x * x;
        int wordShift = s / 64, bitShift = s % 64;
        for (long long r = N - w; r >= 0; r--) {
            const auto& src = dp[r];
            auto& dst = dp[r + w];
            for (int i = W - 1; i >= wordShift; i--) {
                unsigned long long v = src[i - wordShift] << bitShift;
                if (bitShift && i - wordShift > 0) v |= src[i - wordShift - 1] >> (64 - bitShift);
                dst[i] |= v;
            }
        }
    }
    auto covered = [&](long long m) { return (dp[N][m / 64] >> (m % 64)) & 1ULL; };
    long long gaps = 0, lastgap = -1;
    for (long long m = 0; m <= B; m++) if (!covered(m)) lastgap = m;
    for (long long m = 87179; m <= B; m++) if (!covered(m)) gaps++;
    // FNV-1a 64 over coverage bytes, bit m = byte m/8 bit m%8
    unsigned long long h = 14695981039346656037ULL;
    for (long long byte = 0; byte * 8 <= B; byte++) {
        unsigned int b = 0;
        for (int bit = 0; bit < 8; bit++) {
            long long m = byte * 8 + bit;
            if (m <= B && covered(m)) b |= 1u << bit;
        }
        h ^= b; h *= 1099511628211ULL;
    }
    cout << "B=" << B << " vars=" << xs.size() << " gaps_from_87179=" << gaps
         << " last_gap=" << lastgap << " fnv1a=" << hex << h << dec << "\n";
    return gaps == 0 && lastgap == 87178 ? 0 : 1;
}
