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
    
    println!("{}", solve(map));

    Ok(())
}

fn solve(mut map: Vec<Vec<char>>) -> i32 {
    let mut queue = VecDeque::new();
    let mut count = 0;
    
    for i in 0..map.len() {
        for j in 0..map[0].len() {
            if map[i][j] == '#' {
                continue
            }
            
            queue.push_back((i, j));
            
            while let Some((i, j)) = queue.pop_front() {
                if map[i][j] == '#' {
                    continue;
                }

                map[i][j] = '#';
                let offsets = vec![
                    (1, 0),
                    (0, 1),
                    (-1, 0),
                    (0, -1),
                ];
                for offset in offsets {
                    let (i, j) = (i as i32 + offset.0, j as i32 + offset.1);
                    if i < 0 || j < 0 || i >= map.len() as i32 || j >= map[0].len() as i32 {
                        continue;
                    }
                    queue.push_back((i as usize, j as usize));
                }
            }
            
            count += 1;
        }
    }

    count
}