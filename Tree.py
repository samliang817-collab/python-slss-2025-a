import turtle


LEAF_COLOURS = {
    "spring": "#e5bbb2",
    "summer": "#a8d4ad",
    "winter": "#92b9bd",
    "fall": "#e57a44",
}


def draw_tree(branch_length):
    """Draws a tree recursively using turtle graphics."""
    if branch_length < 10:
        turtle.color(LEAF_COLOURS["summer"])
        turtle.begin_fill()
        turtle.circle(3)
        turtle.end_fill()
        turtle.color("brown")
        return  # base case: stop when the branch is too short

    # Draw the current branch
    turtle.forward(branch_length)

    # Right branch
    turtle.right(20)
    draw_tree(branch_length - 15)

    # Left branch
    turtle.left(40)
    draw_tree(branch_length - 15)

    # Return to the original orientation and position
    turtle.right(20)
    turtle.backward(branch_length)


# Setup
turtle.speed("fastest")
turtle.left(90)  # point the turtle upwards
turtle.up()
turtle.backward(100)  # move down to make space for the tree
turtle.down()
turtle.color("brown")

# Draw the tree
draw_tree(80)

# Keep window open until clicked
turtle.done()
