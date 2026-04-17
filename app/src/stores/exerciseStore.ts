import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useExerciseStore = defineStore('exerciseStore', () => {
    const baseTimeline = ref({})
    const currentPhase = ref(0)
    const timelinePhases = ref([])
    const metrics = ref({
        systemMetrics: {
            compromised: 0,
            total: 0,
            progress: 0        
        },
        financialMetrics: {
            budget: 0,
            total: 0,
            estimatedLoss: 0
        },
        timeMetrics: {
            elapsed: 0,
            toDetection: 0,
            toContainment: 0,
            toRecovery: 0
        },
        operationalMetrics: {
            criticalDown:0,
            deadlinesMissed: 0,
            complianceViolations: 0 
        },
        responseMetrics: {
            evidencePreservation: false,
            backupsViable: false,
            payments: false,
            incidentReported: false
        }
    })
    const timeLineEntries = ref([])
    const messageHistory = ref([])
    const decisions = ref([])

    function updateBaseTimeline(exercise: any) {
        if (exercise !== null) {
            baseTimeline.value = exercise
        }
    }

    function updateCurrentPhase(phase: number){
        if(phase !== null){
            currentPhase.value = phase
        }
    }

    function updateTimelinePhases(phases: any){
        if(phases !== null){
            timelinePhases.value = phases
        }
    }
    
    function updateTimelineEntries(timelineEntry:any){
        if(timelineEntry !== null){
            timeLineEntries.value.push(timelineEntry)
        }
    }

    function updateMetrics(newMetrics){
        if(newMetrics !==null){
            metrics.value = newMetrics
        }
    }

    function updateMessageHistory(newMessage) {
        if(newMessage !== null){
            messageHistory.value.push(newMessage)
        }
    }

    function updateDecisions(newDecision) {
        if(newDecision !== null){
            decisions.value.push(newDecision)
        }
    }

    function resetStore() {
        baseTimeline.value = {}
        currentPhase.value = 0
        timelinePhases.value = []
        metrics.value = {
            systemMetrics: {
                compromised: 0,
                total: 0,
                progress: 0        
            },
            financialMetrics: {
                budget: 0,
                total: 0,
                estimatedLoss: 0
            },
            timeMetrics: {
                elapsed: 0,
                toDetection: 0,
                toContainment: 0,
                toRecovery: 0
            },
            operationalMetrics: {
                criticalDown:0,
                deadlinesMissed: 0,
                complianceViolations: 0 
            },
            responseMetrics: {
                evidencePreservation: false,
                backupsViable: false,
                payments: false,
                incidentReported: false
            }
        }
        timeLineEntries.value = []
        messageHistory.value = []
        decisions.value = []
    }

    return {
        baselineExercise: baseTimeline,
        currentPhase,
        timelinePhases,
        timeLineEntries,
        metrics,
        messageHistory,
        decisions,
        updateBaseTimeline,
        updateCurrentPhase,
        updateTimelinePhases,
        updateTimelineEntries,
        updateMetrics,
        updateMessageHistory,
        updateDecisions,
        resetStore
    }
})