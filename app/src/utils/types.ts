interface Message {
  isUser: boolean
  text: string
}

interface ProjectInterface {
    id: string,
    name: string,
    time_modified: number,
    time_created: number,
    conversation_id: string,
    is_deleted: boolean
}