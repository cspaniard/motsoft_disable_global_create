/** @odoo-module **/
import { patch } from "@web/core/utils/patch";
import { many2OneField } from "@web/views/fields/many2one/many2one_field";
import { many2ManyTagsField } from "@web/views/fields/many2many_tags/many2many_tags_field";

// Patch - Many2One
patch(many2OneField, {
    extractProps({ attrs, options }, dynamicInfo) {
        const props = super.extractProps(...arguments);
        props.canQuickCreate = false;
        props.canCreateEdit = false;
        return props;
    },
});

// Patch - Many2ManyTags
patch(many2ManyTagsField, {
    extractProps({ attrs, options }, dynamicInfo) {
        const props = super.extractProps(...arguments);
        props.canQuickCreate = false;
        props.canCreateEdit = false;
        return props;
    },
});
