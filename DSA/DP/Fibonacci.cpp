//this is used when u want all fibonacci values {space and time complexity is O(n)}
#include<iostream>
#include<vector>
using namespace std;
int Fibonacci(int n){
    if(n<=1)
    return n;
    vector<int> dp(n+1,0);
    dp[0]=0;
    dp[1]=1;
    for(int i=2;i<=n;i++)
    {
        dp[i]=dp[i-1]+dp[i-2];
    }
    return dp[n];

}
int main(){
    int n;
    cout<<"Enter the value of n:";
    cin>>n;
    int fib=Fibonacci(n);
    cout<<"Fibonacci of "<<n<<" is "<<fib<<endl;
}
/* this is used when u want only nth fibonacci value {space complexity is O(1) and time complexity is O(n)}
#include <iostream>
using namespace std;
int fib(int n)
{
    int prev2=0;
    int prev1=1;
    int f;
    for(int i=2;i<=n;i++)
    {
        f=prev1+prev2;
        prev2=prev1;
        prev1=f;
    }
    return f;
}
int main() {
    int n;
    cout<<"Enter the value of n";
    cin>>n;
    int f=fib(n);
    cout<<f;
}
*/