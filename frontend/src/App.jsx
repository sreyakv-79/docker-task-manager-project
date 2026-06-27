import { useEffect, useState } from 'react'

function App() {

const [tasks,setTasks]=useState([])
const [task,setTask]=useState("")


const loadTasks=async()=>{

const response=await fetch(
'http://54.226.209.160:5000/tasks'
)

const data=await response.json()

setTasks(data)

}


useEffect(()=>{

loadTasks()

},[])



const addTask=async()=>{

await fetch(
'http://54.226.209.160:5000/tasks',
{
method:'POST',

headers:{
'Content-Type':'application/json'
},

body:JSON.stringify({
task:task
})

}
)

setTask("")

loadTasks()

}



const deleteTask=async(id)=>{

await fetch(
`http://54.226.209.160:5000/tasks/${id}`,
{
method:'DELETE'
}
)

loadTasks()

}


return(

<div>

<h1>Task Manager</h1>

<input
value={task}
onChange={(e)=>setTask(e.target.value)}
placeholder="Enter task"
/>

<button onClick={addTask}>
Add
</button>


{
tasks.map((item)=>(

<div key={item.id}>

{item.task}

<button
onClick={()=>deleteTask(item.id)}
>

Delete

</button>

</div>

))
}

</div>

)

}

export default App
