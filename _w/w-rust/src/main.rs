use std::collections::VecDeque;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    buf.clear();

    let mut map: Vec<Vec<char>> = vec![];
    while std::io::stdin().read_line(&mut buf)? != 0 {
        map.push(buf.trim().to_string().chars().collect());
        buf.clear();
    }

    let mut point_s = None;
    for i in 0..map.len() {
        for j in 0..map[0].len() {
            if map[i][j] == 'A' {
                point_s = Some((i, j));
                break;
            }
        }
        if point_s.is_some() {
            break;
        }
    }

    if let Some(s) = solve(map, point_s.unwrap()) {
        println!("YES");
        println!("{}", s.len());
        println!("{s}");
    } else {
        println!("NO");
    }

    Ok(())
}

fn solve(mut map: Vec<Vec<char>>, point_s: (usize, usize)) -> Option<String> {
    let mut queue = VecDeque::new();

    queue.push_back(((point_s.0 as i32, point_s.1 as i32), "".to_string()));
    while let Some((point, s)) = queue.pop_front() {
        if point.0 < 0
            || point.1 < 0
            || point.0 as usize >= map.len()
            || point.1 as usize >= map[0].len()
        {
            continue;
        }
        if map[point.0 as usize][point.1 as usize] == '#' {
            continue;
        }
        if map[point.0 as usize][point.1 as usize] == 'B' {
            return Some(s);
        }

        map[point.0 as usize][point.1 as usize] = '#';
        let offsets = vec![((1, 0), 'D'), ((0, 1), 'R'), ((-1, 0), 'U'), ((0, -1), 'L')];
        for (offset, c) in offsets {
            let mut s = s.clone();
            s.push(c);
            queue.push_back(((point.0 + offset.0, point.1 + offset.1), s));
        }
    }

    None
}
