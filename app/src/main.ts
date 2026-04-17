import { createApp, h } from 'vue'
import { createPinia } from 'pinia'
import { VueQueryPlugin } from '@tanstack/vue-query'
import {createVuetify} from 'vuetify'

import App from './App.vue'
import router from './router'
import './main.css'
import * as components from 'vuetify/components'
import * as directives from 'vuetify/directives'

const customIconSet = {
  component: (props: any) => h('span', { 
    class: 'material-symbols-outlined' 
  }, props.icon),
}

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(VueQueryPlugin)
app.use(createVuetify({
    components, directives,
    icons: {
        defaultSet: 'custom',
        aliases: {
            prev: 'chevron_left',
            next: 'chevron_right',
            first: 'first_page',
            last: 'last_page',
            sortAsc: 'arrow_upward',
            sortDesc: 'arrow_downward',
            expand: 'keyboard_arrow_down',
            complete: 'check',
            cancel: 'cancel',
            close: 'close',
            delete: 'delete',
            clear: 'clear',
            success: 'check_circle',
            info: 'info',
            warning: 'priority_high',
            error: 'warning',
            search: 'search',
            menu: 'menu',
            subgroup: 'arrow_drop_down',
            dropdown: 'arrow_drop_down',
            edit: 'edit',
            ratingEmpty: 'star_border',
            ratingFull: 'star',
            ratingHalf: 'star_half',
            loading: 'cached',
            checkboxOn: 'check_box',
            checkboxOff: 'check_box_outline_blank',
            checkboxIndeterminate: 'indeterminate_check_box',
            delimiter: 'fiber_manual_record',
            unfold: 'unfold_more',
            file: 'attach_file',
            plus: 'add',
            minus: 'remove',
        },
        sets: {
            custom: customIconSet,
        },
    },
}))

app.mount('#app')
