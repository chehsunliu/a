use std::cmp::{max, min};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let n = buf.trim().parse::<i32>().unwrap();
    buf.clear();

    println!("{}", solve(n));

    Ok(())
}

fn solve(n: i32) -> i32 {
    if n == 0 {
        return 0;
    }

    let mut n2 = n;
    let mut d = 0;
    
    while n2 > 0 {
        d = max(d, n2 % 10);
        n2 /= 10;
    }
    
    solve(n - d) + 1
}

/*
n ~ 10^6
27
27 20 18 10 9 0

f(27) = f(27-7=20) or f(27-2=25)
f(20) = f(20-2=18)
f(25) = f(25-2=23) or f(25-5=20)
f(23) = f(23-2=21) or f(23-3=20)
f(21) = f(21-2=19) or f(21-1=20)
f(19) = f(19-1=18) or f(19-9=10)
f(18) = ...
.
.
f(12) = f(12-1=11) or f(12-2=10)
f(11) = f(11-1=10)
f(10) = f(10-1=9)
f(9) = f(9-9=0)

--

f(153) = f(153-3=150) or f(153-5=148)

*/
