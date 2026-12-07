"""Official Practical 6: Project one vector onto another.

Project [1, 2, 3] onto [1, 1, 1], then check that the remainder
is perpendicular to the direction vector.
"""


def dot_product(vector_a, vector_b):
    """Calculate the dot product of two vectors."""
    return sum(
        component_a * component_b
        for component_a, component_b in zip(vector_a, vector_b)
    )


def project_onto(vector, direction):
    """Return the projection of vector onto direction."""
    direction_length_squared = dot_product(direction, direction)

    if direction_length_squared == 0:
        raise ValueError("Cannot project onto a zero vector.")

    projection_scale = (
        dot_product(vector, direction) / direction_length_squared
    )

    return [
        projection_scale * component
        for component in direction
    ]


def subtract_vectors(vector_a, vector_b):
    """Subtract corresponding components of two vectors."""
    return [
        component_a - component_b
        for component_a, component_b in zip(vector_a, vector_b)
    ]


if __name__ == "__main__":
    vector_to_project = [1, 2, 3]
    direction_vector = [1, 1, 1]

    projection = project_onto(
        vector_to_project,
        direction_vector,
    )
    remainder = subtract_vectors(
        vector_to_project,
        projection,
    )

    remainder_dot_direction = dot_product(
        remainder,
        direction_vector,
    )

    print("Vector being projected:", vector_to_project)
    print("Direction vector:", direction_vector)
    print("Projection:", projection)
    print("Remainder:", remainder)
    print("Remainder dot direction:", remainder_dot_direction)
    print(
        "Remainder is perpendicular:",
        abs(remainder_dot_direction) < 1e-10,
    )
