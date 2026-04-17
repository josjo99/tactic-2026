import { DateTime } from 'luxon'

const millisecondsToTime = (milliseconds: number) => {
    return DateTime.fromMillis(milliseconds).toFormat("dd-LLL-y HH:mm")
}

export { millisecondsToTime }