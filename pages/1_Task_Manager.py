import streamlit as st
from datetime import date
from contextlib import closing
from database import initialize_database, get_connection

# Page configuration
st.set_page_config(
    page_title="Task Manager",
    page_icon="📝",
    layout="wide"
)

initialize_database()

st.title("📝 Daily Task Manager")
st.write("Create, organize and manage your daily tasks.")
st.divider()

# Add new task
st.subheader("➕ Add New Task")

with st.form("add_task_form"):

    title = st.text_input("Task Title")

    description = st.text_area("Task Description")

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "Category",
            ["Study", "Project", "Placement",
             "Personal", "Health", "Other"]
        )

        deadline = st.date_input(
            "Deadline",
            value=date.today()
        )

    with col2:
        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

        estimated_minutes = st.number_input(
            "Estimated Duration (Minutes)",
            min_value=1,
            max_value=1440,
            value=30
        )

    submitted = st.form_submit_button(
        "➕ Add Task",
        use_container_width=True
    )

    if submitted:
        if not title.strip():
            st.error("Please enter a task title.")
        else:
            with closing(get_connection()) as conn:
                conn.execute("""
                    INSERT INTO tasks
                    (title, description, category, priority,
                     deadline, estimated_minutes)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    title.strip(),
                    description,
                    category,
                    priority,
                    str(deadline),
                    estimated_minutes
                ))
                conn.commit()

            st.success("Task added successfully!")

st.divider()

# Display tasks
st.subheader("📋 Your Tasks")

status_filter = st.selectbox(
    "Filter by Status",
    ["All", "Pending", "Completed"]
)

with closing(get_connection()) as conn:

    if status_filter == "All":
        tasks = conn.execute(
            "SELECT * FROM tasks ORDER BY id DESC"
        ).fetchall()
    else:
        tasks = conn.execute("""
            SELECT * FROM tasks
            WHERE status = ?
            ORDER BY id DESC
        """, (status_filter,)).fetchall()

if not tasks:
    st.info("No tasks found.")

for task in tasks:

    with st.container(border=True):

        st.markdown(f"### {task['title']}")

        st.write("Description:", task["description"])
        st.write("Category:", task["category"])
        st.write("Priority:", task["priority"])
        st.write("Deadline:", task["deadline"])
        st.write("Duration:", task["estimated_minutes"], "minutes")
        st.write("Status:", task["status"])

        col1, col2 = st.columns(2)

        with col1:
            if task["status"] == "Pending":
                if st.button(
                    "✅ Complete",
                    key=f"complete_{task['id']}"
                ):
                    with closing(get_connection()) as conn:
                        conn.execute("""
                            UPDATE tasks
                            SET status = 'Completed'
                            WHERE id = ?
                        """, (task["id"],))
                        conn.commit()

                    st.rerun()

        with col2:
            if st.button(
                "🗑️ Delete",
                key=f"delete_{task['id']}"
            ):
                with closing(get_connection()) as conn:
                    conn.execute(
                        "DELETE FROM tasks WHERE id = ?",
                        (task["id"],)
                    )
                    conn.commit()

                st.rerun()