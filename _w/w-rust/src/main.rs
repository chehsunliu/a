use std::cell::Cell;
use std::cmp::max;
use std::collections::{HashMap, HashSet, VecDeque};
use std::fmt::Formatter;

#[derive(Debug, Clone)]
struct Node {
    location: Cell<Option<(i32, i32)>>,
    relative_locations: Vec<RelativeLocation>,
}

#[derive(Clone)]
enum RelativeLocation {
    IsFrom {
        label_other: String,
        x_offset: i32,
        y_offset: i32,
    },
    IsBetween {
        label_left: String,
        label_right: String,
    },
    // IsBetween2 {
    //     label_parent: String,
    //     label_other: String,
    // },
}

impl Node {
    fn new() -> Node {
        Node {
            location: Cell::new(None),
            relative_locations: vec![],
        }
    }
}

impl std::fmt::Display for Node {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match &self.location.get() {
            Some((x, y)) => {
                write!(
                    f,
                    "Node[loc={},{} | relatives={:?}]",
                    x, y, self.relative_locations
                )
            }
            None => {
                write!(f, "Node[loc= | relatives={:?}]", self.relative_locations)
            }
        }
    }
}

impl std::fmt::Debug for RelativeLocation {
    fn fmt(&self, f: &mut Formatter<'_>) -> std::fmt::Result {
        match &self {
            RelativeLocation::IsFrom {
                label_other: label,
                x_offset,
                y_offset,
            } => {
                write!(f, "from({}, {},{})", label, x_offset, y_offset)
            }
            RelativeLocation::IsBetween {
                label_left: label1,
                label_right: label2,
            } => {
                write!(f, "between({}, {})", label1, label2)
            } // RelativeLocation::IsBetween2 {
              //     label_parent,
              //     label_other,
              // } => {
              //     write!(f, "between2({}, {})", label_parent, label_other)
              // }
        }
    }
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();
    let mut nodes: HashMap<String, Node> = HashMap::new();

    while std::io::stdin().read_line(&mut buf)? > 0 {
        let line = buf.trim();
        if line.contains("is at") {
            let (label, token2) = line.split_once(" is at ").unwrap();
            let (x, y) = token2.split_once(',').unwrap();
            let (x, y) = (x.parse::<i32>().unwrap(), y.parse::<i32>().unwrap());

            let node1 = nodes.entry(label.to_string()).or_insert(Node::new());
            node1.location.set(Some((x, y)));
        } else if line.contains("is between") {
            let (label, token2) = line.split_once(" is between ").unwrap();
            let (label_left, label_right) = token2.split_once(" and ").unwrap();

            let node = nodes.entry(label.to_string()).or_insert(Node::new());
            node.relative_locations.push(RelativeLocation::IsBetween {
                label_left: label_left.to_string(),
                label_right: label_right.to_string(),
            });
            // nodes
            //     .entry(label_left.to_string())
            //     .or_insert(Node::new())
            //     .relative_locations
            //     .push(RelativeLocation::IsBetween2 {
            //         label_parent: label.to_string(),
            //         label_other: label_right.to_string(),
            //     });
            // nodes
            //     .entry(label_right.to_string())
            //     .or_insert(Node::new())
            //     .relative_locations
            //     .push(RelativeLocation::IsBetween2 {
            //         label_parent: label.to_string(),
            //         label_other: label_left.to_string(),
            //     });
        } else {
            let (label, token2) = line.split_once(" is ").unwrap();
            let (token2, label_other) = token2.split_once(" from ").unwrap();
            let (x, y) = token2.split_once(',').unwrap();
            let (x_offset, y_offset) = (x.parse::<i32>().unwrap(), y.parse::<i32>().unwrap());

            let node = nodes.entry(label.to_string()).or_insert(Node::new());
            node.relative_locations.push(RelativeLocation::IsFrom {
                label_other: label_other.to_string(),
                x_offset,
                y_offset,
            });

            let node_other = nodes.entry(label_other.to_string()).or_insert(Node::new());
            node_other
                .relative_locations
                .push(RelativeLocation::IsFrom {
                    label_other: label.to_string(),
                    x_offset: -x_offset,
                    y_offset: -y_offset,
                });
        }

        buf.clear();
    }

    let ans = solve(&mut nodes);
    nodes.iter().for_each(|(k, node)| {
        println!("{}: {}", k, node);
    });
    println!("> {}", ans);

    Ok(())
}

fn solve(nodes: &HashMap<String, Node>) -> String {
    // for label in nodes.keys() {
    //     f(label, nodes, &mut HashSet::new());
    // }
    f("SHOVEL", nodes, &mut HashSet::new());
    format!("{:?}", nodes.get("SHOVEL").unwrap().location.get())
}

fn f<'a>(target: &'a str, nodes: &'a HashMap<String, Node>, visited: &mut HashSet<&'a str>) {
    // eprintln!("--- {}", target);

    let node = nodes.get(target).unwrap();
    visited.insert(target);

    for r in node.relative_locations.iter() {
        match &r {
            RelativeLocation::IsFrom {
                label_other,
                x_offset,
                y_offset,
            } => {
                if !visited.contains(label_other.as_str()) {
                    f(label_other, nodes, visited);
                }

                let node_other = nodes.get(label_other).unwrap();
                match (node.location.get(), node_other.location.get()) {
                    (Some(loc), None) => {
                        let new_loc = (loc.0 - *x_offset, loc.1 - *y_offset);
                        node_other.location.set(Some(new_loc));
                    }
                    (None, Some(loc_other)) => {
                        let new_loc = (loc_other.0 + *x_offset, loc_other.1 + *y_offset);
                        node.location.set(Some(new_loc));
                    }
                    _ => {}
                }
            }
            RelativeLocation::IsBetween {
                label_left,
                label_right,
            } => {
                if !visited.contains(label_left.as_str()) {
                    f(label_left, nodes, visited);
                }
                if !visited.contains(label_right.as_str()) {
                    f(label_right, nodes, visited);
                }

                let node_left = nodes.get(label_left).unwrap();
                let node_right = nodes.get(label_right).unwrap();

                match (node_left.location.get(), node_right.location.get()) {
                    (Some((x_left, y_left)), Some((x_right, y_right))) => {
                        let new_loc = ((x_left + x_right) / 2, (y_left + y_right) / 2);
                        node.location.set(Some(new_loc));
                    }
                    _ => {}
                }
            }
        }
    }
}
