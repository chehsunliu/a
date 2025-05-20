use std::collections::HashMap;

fn parse_pair(s: &str) -> (i32, i32) {
    let (a, b) = s
        .trim_end()
        .split_once(' ')
        .map(|(a, b)| (a.parse::<usize>().unwrap(), b.parse::<usize>().unwrap()))
        .unwrap();
    (a as i32, b as i32)
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    let (n, _) = parse_pair(&buf);
    let n = n as usize;
    buf.clear();

    let mut edges: HashMap<usize, Vec<usize>> = HashMap::new();
    for i in 0..n {
        edges.insert(i, vec![]);
    }

    while std::io::stdin().read_line(&mut buf)? != 0 {
        let (a, b) = parse_pair(&buf);
        let (a, b) = (a as usize - 1, b as usize - 1);
        edges.get_mut(&a).unwrap().push(b);
        edges.get_mut(&b).unwrap().push(a);
        buf.clear();
    }

    if let Some(path) = solve(n, edges) {
        println!("{}", path.len());
        println!(
            "{}",
            path.iter()
                .map(|i| (i + 1).to_string())
                .collect::<Vec<String>>()
                .join(" ")
        );
    } else {
        println!("IMPOSSIBLE");
    }

    Ok(())
}

#[derive(Clone, Copy, Debug, PartialOrd, PartialEq)]
enum State {
    Idle,
    InProgress,
    Done,
}

fn solve(n: usize, edges: HashMap<usize, Vec<usize>>) -> Option<Vec<usize>> {
    let mut stack = vec![];
    let mut states = vec![State::Idle; n];
    let mut steps = vec![0; n];

    for s in 0..n {
        if states[s] == State::Done {
            continue;
        }

        assert_eq!(states[s], State::Idle);

        stack.push((s, 0));

        while let Some((u, i)) = stack.pop() {
            if i >= edges[&u].len() {
                states[u] = State::Done;
                continue;
            }

            states[u] = State::InProgress;
            stack.push((u, i + 1));

            let v = edges[&u][i];
            match states[v] {
                State::Idle => {
                    stack.push((v, 0));
                    steps[v] = steps[u] + 1;
                }
                State::InProgress => {
                    if steps[u] - steps[v] > 1 {
                        let mut ans: Vec<usize> = vec![];
                        ans.push(v);
                        while let Some((u_prev, _)) = stack.pop() {
                            if u_prev == v {
                                break;
                            }
                            ans.push(u_prev);
                        }
                        ans.push(v);
                        return Some(ans);
                    }
                }
                State::Done => {}
            }
        }
    }

    None
}

//   1 - 5
//  / \ / \
// 2   3  |
//  \     /
//   4 --
